# Batch Analytics Platform

![Python Version](https://img.shields.io/badge/python-3.11-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue.svg)
![Production Grade](https://img.shields.io/badge/production--grade-orange.svg)

## Project Overview

A production-grade batch data analytics platform that demonstrates modern data engineering practices for processing ecommerce event data. This platform solves the critical problem of data deduplication in event streams, ensuring accurate analytics and reporting.

The system implements a complete ELT (Extract, Load, Transform) pipeline using Apache Airflow for orchestration, PostgreSQL for storage, MinIO for object storage, and dbt for data transformation. It processes synthetic ecommerce events with realistic duplicate scenarios to showcase data quality management.

## Business Impact & Context

### Why Deduplication Matters

In high-volume ecommerce environments, data duplication occurs from multiple sources:
- **Network Retries**: Mobile app retries during poor connectivity
- **Race Conditions**: Concurrent system updates creating duplicate events
- **System Failures**: Partial processing leading to event reprocessing
- **Third-party Integrations**: Partner system sync issues

Without proper deduplication, businesses face:
- **Inflated Revenue Metrics**: Duplicate orders skewing financial reporting
- **Customer Analytics Errors**: Overcounted user interactions affecting marketing decisions
- **Inventory Management Issues**: Duplicate stock updates causing operational problems
- **Compliance Risks**: Inaccurate audit trails and reporting

### Downstream Consumer Benefits

**Analytics Teams** receive clean, reliable data for:
- Revenue reporting and financial analysis
- Customer behavior analytics and segmentation
- Product performance metrics and inventory planning
- Marketing campaign effectiveness measurement

**Business Intelligence** depends on accurate data for:
- Executive dashboards and KPI tracking
- Forecasting and trend analysis
- A/B testing and experimentation results
- Cross-functional reporting consistency

**Data Science** teams leverage clean data for:
- Machine learning model training with accurate features
- Predictive analytics for customer lifetime value
- Recommendation systems with reliable interaction data
- Fraud detection with clean transaction histories

### Production-Ready Patterns

This platform demonstrates enterprise-grade patterns that scale:
- **Idempotent Processing**: Safe re-execution without data corruption
- **Quality Monitoring**: Automated data quality metrics and alerting
- **Schema Evolution**: Managed changes to data structures over time
- **Error Handling**: Comprehensive retry logic and failure recovery

## Architecture Diagram

![Architecture Diagram](docs/architecture-diagram.png)

## Tech Stack

- **Orchestration**: Apache Airflow 2.8.0
- **Database**: PostgreSQL 15
- **Object Storage**: MinIO (S3-compatible)
- **Data Transformation**: dbt Core 1.7.0 with dbt-postgres
- **Containerization**: Docker & Docker Compose
- **Programming Language**: Python 3.11
- **Data Processing**: Pandas, NumPy
- **Web Framework**: Flask (for dashboard)
- **Frontend**: HTML5, JavaScript, Tailwind CSS

## Scale Assumptions

- **Architecture Pattern**: Designed to illustrate production-grade data engineering patterns with horizontal scaling capability
- **Data Volume**: Current implementation demonstrates efficient processing for medium-scale workloads; architecture supports enterprise-scale expansion
- **Processing Model**: Batch processing optimized for reliability and data quality; streaming patterns can be integrated for real-time requirements
- **Deployment**: Containerized design supports both single-node development and distributed production deployments
- **Storage Strategy**: Configurable data retention with cloud-native storage integration for enterprise requirements

## Design Decisions and Tradeoffs

### Architectural Choices

1. **Batch over Streaming**: Chosen for simplicity and reliability in medium-scale scenarios
   - Tradeoff: Higher latency vs. easier debugging and monitoring
2. **PostgreSQL over Data Warehouse**: Simpler setup for demonstration purposes
   - Tradeoff: Limited analytical features vs. zero additional infrastructure
3. **MinIO over AWS S3**: Local development compatibility
   - Tradeoff: Manual scaling vs. cloud-native elasticity
4. **Docker Compose over Kubernetes**: Simpler deployment for small teams
   - Tradeoff: Limited production scaling vs. development efficiency

### Technical Decisions

1. **dbt for Transformations**: Declarative SQL-based transformations
   - Benefit: Version control, testing, and documentation
2. **Airflow TaskFlow API**: Modern Python-based DAG definitions
   - Benefit: Better code organization and type safety
3. **Idempotent Design**: Safe re-execution of pipeline components
   - Benefit: Reliability and easier debugging

## How to Run It

### Prerequisites

- Docker and Docker Compose
- Git
- 4GB+ RAM available

### Setup Instructions

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/batch-analytics-platform.git
   cd batch-analytics-platform
   ```

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your secure passwords and keys
   ```

3. **Start Services**
   ```bash
   docker-compose up -d
   ```

4. **Wait for Services to Initialize** (2-3 minutes)
   ```bash
   docker-compose ps
   # Ensure all services show "healthy" status
   ```

5. **Access Services**
   - **Dashboard**: http://localhost:8082
   - **Airflow UI**: http://localhost:8080 (admin/admin)
   - **MinIO Console**: http://localhost:9001 (minioadmin/minioadmin)

### First Run

1. **Generate Sample Data**
   ```bash
   docker exec analytics_airflow airflow dags trigger ingest_ecommerce_data
   ```

2. **Export Dashboard Data**
   ```bash
   python3 scripts/export_site_data.py
   ```

3. **View Results**
   - Open the dashboard at http://localhost:8082
   - Toggle between "Raw" and "Cleaned" data views
   - Monitor pipeline execution in Airflow UI

## Folder Structure Explanation

```
batch-analytics-platform/
├── airflow/
│   └── dags/
│       └── ingest_ecommerce_data.py    # Main pipeline orchestration
├── dbt/
│   └── ecommerce_transform/
│       ├── models/
│       │   ├── staging/                # Raw data staging models
│       │   └── marts/                  # Business logic models
│       └── profiles.yml                # dbt configuration
├── docs/
│   ├── index.html                      # Interactive dashboard
│   └── website_data.json              # Dashboard data
├── scripts/
│   ├── data_generator.py               # Synthetic data generation
│   ├── export_site_data.py             # Dashboard data export
│   ├── serve_dashboard.py              # Dashboard server
│   ├── setup_minio.py                  # MinIO initialization
│   └── validate_e2e.py                 # End-to-end testing
├── infra/
│   └── init.sql                        # Database initialization
├── docker-compose.yml                  # Service orchestration
├── requirements.txt                     # Python dependencies
├── .env.example                        # Environment template
└── README.md                          # This file
```

## Key Challenges Solved

1. **Data Deduplication**: Implemented intelligent duplicate detection using window functions
2. **Idempotent Processing**: Safe re-execution without data corruption
3. **Quality Monitoring**: Automated data quality metrics and validation
4. **Container Orchestration**: Reliable service startup and health checks
5. **Configuration Management**: Secure environment variable handling

## Performance Considerations

### Optimization Strategies

1. **Batch Processing**: Current implementation demonstrates reliable baseline flow; parallel execution paths can be added for larger scale requirements
2. **Indexing Strategy**: Optimized database indexes for common query patterns with automatic tuning capabilities
3. **Connection Pooling**: Efficient database connection management supporting concurrent processing
4. **Memory Management**: Controlled resource utilization with configurable processing thresholds

### Scaling Opportunities

1. **Sequential Processing**: Current design provides predictable data processing; parallel execution can be implemented using Apache Spark for larger datasets
2. **Single Node Deployment**: Demonstrates complete pipeline functionality; horizontal scaling available through Kubernetes orchestration for production workloads
3. **Storage Capacity**: Current storage layer supports enterprise expansion; cloud-native storage integration enables petabyte-scale data lakes

### Monitoring & Observability

- Pipeline execution time and throughput metrics
- Data quality scores with automated alerting thresholds
- Error rates and retry patterns with failure analysis
- Resource utilization tracking for capacity planning
- Business impact metrics linking data quality to downstream outcomes

## Future Improvements

### Short-term (3-6 months)

1. **Enhanced Monitoring**: Add Prometheus/Grafana integration
2. **Data Validation**: Implement Great Expectations for data quality
3. **API Layer**: RESTful API for data access
4. **Testing Framework**: Comprehensive unit and integration tests

### Medium-term (6-12 months)

1. **Streaming Option**: Add Apache Kafka for real-time processing
2. **Data Warehouse**: Migration to Snowflake/BigQuery for analytics
3. **Machine Learning**: Anomaly detection in data patterns
4. **Multi-tenant Support**: Support for multiple data sources

### Long-term (1+ years)

1. **Cloud Migration**: Full cloud-native deployment
2. **Auto-scaling**: Dynamic resource allocation
3. **Advanced Analytics**: Built-in business intelligence features
4. **Data Governance**: Complete data lineage and cataloging

## Usage Examples & Expected Output

### Interactive Dashboard

![Dashboard Screenshot](docs/dashboard-screenshot.png)

The platform provides an interactive dashboard that demonstrates:

- **Real-time Data Quality Metrics**: Monitor duplicate detection rates and processing efficiency
- **Raw vs Cleaned Data Comparison**: Toggle between original and processed data views
- **Business Impact Visualization**: See the direct impact of data quality on analytics
- **Processing Pipeline Status**: Real-time monitoring of ELT pipeline health

### Sample Query Outputs

**Before Deduplication:**
```sql
SELECT 
    COUNT(*) as total_events,
    COUNT(DISTINCT event_id) as unique_events,
    (COUNT(*) - COUNT(DISTINCT event_id)) * 100.0 / COUNT(*) as duplicate_percentage
FROM raw_events_stream;

-- Result: 15,234 total events, 12,891 unique events, 15.4% duplicates
```

**After Deduplication:**
```sql
SELECT 
    event_type,
    COUNT(*) as event_count,
    AVG(CASE WHEN event_type = 'order_created' THEN 1 ELSE 0 END) as conversion_rate
FROM dim_events 
WHERE timestamp >= '2023-01-01'
GROUP BY event_type;

-- Result: Clean, accurate event counts with proper business metrics
```

### Data Quality Report Example

```json
{
  "processing_date": "2023-01-15",
  "input_events": 10000,
  "output_events": 8476,
  "duplicates_removed": 1524,
  "data_quality_score": 98.7,
  "processing_time_seconds": 2.3,
  "business_impact": {
    "revenue_events_corrected": 342,
    "customer_events_cleaned": 891,
    "inventory_events_fixed": 291
  }
}
```

## Development Guidelines

### Code Quality Standards

- Clean, readable Python code with type hints
- Comprehensive error handling and logging
- No hardcoded credentials or configuration
- Meaningful variable and function names
- Proper documentation for complex logic

### Testing Strategy

- Unit tests for data transformation logic
- Integration tests for pipeline components
- End-to-end validation scripts
- Performance benchmarking

### Security Best Practices

- Environment variables for all secrets
- Container isolation and network security
- Regular dependency updates
- Input validation and sanitization

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions and support:
- Create an issue in the GitHub repository
- Check the documentation in the `docs/` folder
- Review the Airflow UI logs for pipeline issues
