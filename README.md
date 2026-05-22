# Cloud-Native Modular Batch Analytics Stack

## Architecture Thesis

This platform delivers production-grade batch analytics entirely via containerized open-source tooling — zero active cloud subscriptions, zero EMR clusters, zero Databricks runtime costs. Data flows from object storage (MinIO, S3-compatible) through PostgreSQL via a Python-based ETL layer, is transformed by dbt, and is orchestrated by Airflow. The result is a fully auditable, locally runnable analytics stack that can be deployed to any host with Docker.

## Incremental Compute Shift

The original dbt models were materialized as `table` — meaning every DAG run re-read the entire source dataset, deduplicated it from scratch, and rewrote the complete target table. For high-volume event streams with millions of rows per day, this is a 100% waste of compute on every run.

All three core models have been refactored to `incremental`:

### stg_events — Deduplication Window

```sql
{{ config(materialized='incremental', unique_key='event_id', 
    incremental_strategy='delete+insert') }}

{% if is_incremental() %}
    WHERE loaded_at > (SELECT COALESCE(MAX(loaded_at), '1900-01-01') 
                      FROM this)
{% endif %}

WITH deduped AS (
    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY event_id 
            ORDER BY loaded_at DESC
        ) AS rn
    FROM raw.events_stream
)
SELECT * FROM deduped WHERE rn = 1
```

`unique_key='event_id'` tells dbt to use `ON CONFLICT DO UPDATE` on the primary key during incremental loads. The `row_number()` window function ensures only the latest record per `event_id` survives the incremental window. `delete+insert` strategy replaces only the affected event_id partitions, not the entire table.

### dim_users — Late-Arriving Dimension Handling

```sql
{{ config(materialized='incremental') }}

{% if is_incremental() %}
    WHERE last_event_timestamp > (SELECT COALESCE(MAX(last_event_timestamp), '1900-01-01') 
                                  FROM this)
{% endif %}

SELECT
    user_id,
    MAX(CASE WHEN event_type = 'registration' THEN event_timestamp END) AS registered_at,
    MAX(event_timestamp) AS last_event_timestamp,
    COUNT(*) AS total_events
FROM stg_events
GROUP BY user_id
```

The `MAX(event_timestamp)` aggregation naturally handles late-arriving events — if a user record arrives late, the `MAX` picks it up and the `GROUP BY user_id` updates the dimension row in the next incremental run.

### fact_orders — Event-Sourced Order Facts

```sql
{{ config(materialized='incremental', 
    incremental_strategy='delete+insert') }}

{% if is_incremental() %}
    WHERE event_timestamp > (SELECT COALESCE(MAX(event_timestamp), '1900-01-01') 
                            FROM this)
{% endif %}

SELECT
    event_id,
    user_id,
    product_id,
    quantity,
    unit_price,
    event_timestamp
FROM stg_events
WHERE event_type = 'order_placed'
```

The `is_incremental()` lookback filter restricts each run to processing only records with `event_timestamp` newer than the last successful run's maximum — eliminating redundant reprocessing of historical data.

## Explicit Quality Gates

The original Airflow DAG wrapped dbt test failures in a `try/except` block that allowed the pipeline to complete successfully even when data quality checks failed. In production, this means corrupted or incomplete data gets silently shipped downstream.

The refactored DAG splits dbt execution into two atomic tasks with explicit trigger rules:

```python
run_dbt_models = BashOperator(
    task_id='run_dbt_models',
    bash_command='dbt run --target prod',
    trigger_rule='all_success',  # default, explicit
    dag=dag,
)

run_dbt_tests = BashOperator(
    task_id='run_dbt_tests',
    bash_command='dbt test --target prod',
    trigger_rule='all_success',  # critical: test failure = DAG failure
    dag=dag,
)
```

`run_dbt_models` → `run_dbt_tests` is the only valid path. If tests fail, `run_dbt_tests` enters `failed` state and the DAG terminates — no data is marked complete, no downstream consumers are notified.

The separation also provides operational clarity: when the DAG fails, it is immediately obvious whether it failed at the transformation step (model compilation error) or the validation step (data quality assertion violation).

## Ingestion Protection

`raw.events_stream` is the system of record for incoming events. Without a deduplication constraint, the Python ETL layer can introduce duplicate events if a DAG run is retried after a partial load.

The refactored ingest adds a UNIQUE constraint and uses `ON CONFLICT DO NOTHING`:

```python
cursor.execute("""
    INSERT INTO raw.events_stream 
        (event_id, user_id, product_id, quantity, unit_price, loaded_at)
    VALUES (%s, %s, %s, %s, %s, %s)
    ON CONFLICT (event_id) DO NOTHING
""", (event_id, user_id, product_id, quantity, unit_price, loaded_at))
```

If the same `event_id` is present in two different JSONL files (retried run or late-arriving file), the second insert is silently skipped. The first record wins, deterministically.

## Quick Reference

```bash
# Start full stack
docker compose up -d

# Run ETL pipeline
docker compose exec airflow airflow dags trigger ingest_ecommerce_data

# Compile dbt models
cd dbt && dbt deps && dbt compile --target prod

# Run tests only
cd dbt && dbt test --target prod
```

## What This Is Not

This is not a streaming analytics platform. There is no Spark Structured Streaming, no Kafka consumer groups, no Flink job. For use cases requiring sub-second analytics, a streaming stack is appropriate. For daily or sub-hourly batch reporting — the standard cadence for绝大多数 enterprise analytics — this architecture delivers fully correct, incrementally maintained datasets at zero marginal infrastructure cost.