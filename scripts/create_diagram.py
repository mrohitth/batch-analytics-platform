#!/usr/bin/env python3
"""
Create ASCII architecture diagram for Batch Analytics Platform
"""

def create_ascii_diagram():
    """Create an ASCII representation of the architecture."""
    
    diagram = """
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        BATCH ANALYTICS PLATFORM ARCHITECTURE                    │
└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────┐ ┌─────────────┐ ┌─────────────┐    ┌─────────────────────────┐
│  Ecommerce  │ │   User      │ │   Product   │    │                         │
│   Events    │ │  Activity   │ │   Updates   │───▶│   MinIO Object Storage  │
│             │ │             │ │             │    │   (S3-Compatible)      │
└─────────────┘ └─────────────┘ └─────────────┘    │                         │
                                              └─────────────┬───────────┘
                                                            │
                                                            ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        APACHE AIRFLOW ORCHESTRATION                             │
│                                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │ Generate    │───▶│  Upload to  │───▶│  Load to    │───▶│  Run dbt    │     │
│  │   Data      │    │   MinIO     │    │ PostgreSQL  │    │ Transform   │     │
│  └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘     │
└─────────────────────────────────────────────────────────────────────────────────┘
                                                            │
                                                            ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          POSTGRESQL DATA WAREHOUSE                               │
│                                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │   Raw       │    │   Staging   │    │  Cleaned    │    │ Analytics   │     │
│  │  Events     │───▶│   Tables    │───▶│    Data     │───▶│   Marts     │     │
│  └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘     │
└─────────────────────────────────────────────────────────────────────────────────┘
                                                            │
                                                            ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         DBT TRANSFORMATIONS                                     │
│                                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │   stg_      │    │   int_      │    │   dim_      │    │   fact_     │     │
│  │  events     │───▶│deduplication│───▶│   users     │───▶│  orders     │     │
│  │             │    │   metrics   │    │             │    │             │     │
│  └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘     │
└─────────────────────────────────────────────────────────────────────────────────┘
                                                            │
                                                            ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                     INTERACTIVE DASHBOARD & APIS                                 │
│                                                                                 │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │   Raw vs    │    │  Data       │    │  Business   │    │   Export    │     │
│  │  Cleaned    │    │ Quality     │    │  Metrics    │    │   Reports   │     │
│  │ Comparison  │    │  Metrics    │    │             │    │             │     │
│  └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘     │
└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────────┐
│                          CONTAINERIZED DEPLOYMENT                               │
│                                                                                 │
│  🐳 Docker Compose | ☁️ Cloud-Ready | 🔄 Production-Grade | 📊 Real-time       │
│                                                                                 │
│  Services: PostgreSQL, MinIO, Airflow, Dashboard, Monitoring                    │
└─────────────────────────────────────────────────────────────────────────────────┘
"""
    
    # Save to file
    with open('/Users/MTTH/Documents/project1/docs/architecture-diagram.txt', 'w') as f:
        f.write(diagram)
    
    print("✅ ASCII architecture diagram created successfully!")
    return diagram

if __name__ == '__main__':
    create_ascii_diagram()
