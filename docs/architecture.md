# Architecture Diagram

## System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Data Source   │───▶│   MinIO/S3      │───▶│   Airflow       │
│  (Generator)    │    │  Object Storage │    │  Orchestrator   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Dashboard     │◀───│   dbt Models    │◀───│   PostgreSQL    │
│  (Visualization)│    │ (Transformations)│    │   Data Warehouse│
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## Data Flow

1. **Data Generation**: Synthetic ecommerce events with realistic duplicates
2. **Object Storage**: Events stored in MinIO (S3-compatible)
3. **Orchestration**: Airflow manages pipeline execution
4. **Data Loading**: PostgreSQL serves as the data warehouse
5. **Transformation**: dbt applies business logic and deduplication
6. **Visualization**: Interactive dashboard displays results

## Technology Stack

- **Container Platform**: Docker & Docker Compose
- **Orchestration**: Apache Airflow 2.8.0
- **Database**: PostgreSQL 15
- **Storage**: MinIO (S3-compatible)
- **Transformation**: dbt Core 1.7.0
- **Visualization**: Flask + HTML/JavaScript

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Docker Host                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐         │
│  │  Airflow    │ │ PostgreSQL  │ │   MinIO     │         │
│  │  Container  │ │  Container  │ │  Container  │         │
│  └─────────────┘ └─────────────┘ └─────────────┘         │
│                                                             │
│  ┌─────────────┐                                           │
│  │ Dashboard   │                                           │
│  │  Container  │                                           │
│  └─────────────┘                                           │
└─────────────────────────────────────────────────────────────┘
```

*Note: This is a text-based architecture diagram. For a visual diagram, 
create an image file at `docs/images/architecture-diagram.png`*
