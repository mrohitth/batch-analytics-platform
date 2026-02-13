# Batch Analytics Platform

## Project Overview

A production-grade batch data analytics platform that demonstrates modern data engineering practices for processing ecommerce event data. This platform solves the critical problem of data deduplication in event streams, ensuring accurate analytics and reporting.

The system implements a complete ELT (Extract, Load, Transform) pipeline using Apache Airflow for orchestration, PostgreSQL for storage, MinIO for object storage, and dbt for data transformation. It processes synthetic ecommerce events with realistic duplicate scenarios to showcase data quality management.

## Architecture Diagram

![Architecture Diagram](docs/architecture-diagram.png)

*Note: Architecture diagram should be added to docs/architecture-diagram.png*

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

- **Data Volume**: Designed for 10K-100K events per batch
- **Batch Frequency**: Hourly to daily processing
- **Storage**: Optimized for medium-scale datasets (GBs, not TBs)
- **Concurrency**: Single-node deployment with horizontal scaling capability
- **Retention**: Configurable data retention policies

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

1. **Batch Processing**: Optimized for medium-scale data volumes
2. **Indexing Strategy**: Proper database indexes for common query patterns
3. **Connection Pooling**: Efficient database connection management
4. **Memory Management**: Controlled memory usage in data processing

### Bottlenecks and Solutions

1. **Sequential Processing**: Current design processes data sequentially
   - Solution: Parallel processing for larger datasets
2. **Single Node Deployment**: Limited by single machine resources
   - Solution: Horizontal scaling with distributed processing

### Monitoring Metrics

- Pipeline execution time
- Data quality scores
- Error rates and retry attempts
- Resource utilization (CPU, memory, storage)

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
