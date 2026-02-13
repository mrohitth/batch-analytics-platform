.PHONY: help build up down logs clean test lint format validate

# Default target
help:
	@echo "Batch Analytics Platform - Available Commands:"
	@echo ""
	@echo "  build     Build all Docker images"
	@echo "  up        Start all services in detached mode"
	@echo "  down      Stop and remove all services"
	@echo "  logs      Show logs for all services"
	@echo "  clean     Remove containers, images, and volumes"
	@echo "  test      Run all tests"
	@echo "  lint      Run code linting"
	@echo "  format    Format code"
	@echo "  validate  Validate dbt models"
	@echo "  data      Generate sample data"
	@echo "  dashboard Start dashboard only"

# Build Docker images
build:
	docker-compose build

# Start services
up:
	docker-compose up -d
	@echo "Services starting... Wait 2-3 minutes for full initialization"
	@echo "Dashboard: http://localhost:8082"
	@echo "Airflow: http://localhost:8080 (admin/admin)"

# Stop services
down:
	docker-compose down

# Show logs
logs:
	docker-compose logs -f

# Clean up everything
clean:
	docker-compose down -v --rmi all
	docker system prune -f

# Run tests
test:
	@echo "Running end-to-end validation..."
	docker exec analytics_airflow python /opt/airflow/scripts/validate_e2e.py

# Lint code
lint:
	@echo "Linting Python code..."
	docker exec analytics_airflow flake8 /opt/airflow/scripts/ --max-line-length=100 --ignore=E203,W503
	@echo "Linting dbt models..."
	docker exec analytics_airflow dbt --project-dir /dbt/ecommerce_transform lint

# Format code
format:
	@echo "Formatting Python code..."
	docker exec analytics_airflow black /opt/airflow/scripts/ --line-length=100
	@echo "Formatting dbt models..."
	docker exec analytics_airflow dbt --project-dir /dbt/ecommerce_transform format

# Validate dbt models
validate:
	@echo "Validating dbt models..."
	docker exec analytics_airflow dbt --project-dir /dbt/ecommerce_transform parse
	docker exec analytics_airflow dbt --project-dir /dbt/ecommerce_transform test

# Generate sample data
data:
	@echo "Generating sample data..."
	docker exec analytics_airflow airflow dags trigger ingest_ecommerce_data

# Start dashboard only
dashboard:
	@echo "Starting dashboard..."
	docker-compose up -d dashboard
	@echo "Dashboard: http://localhost:8082"

# Development setup
dev-setup: build up
	@echo "Waiting for services to be healthy..."
	@sleep 30
	@echo "Setting up MinIO bucket..."
	docker exec analytics_airflow python /opt/airflow/scripts/setup_minio.py
	@echo "Generating initial data..."
	make data
	@echo "Development environment ready!"

# Production deployment check
prod-check:
	@echo "Checking production readiness..."
	@test -f .env || (echo "❌ .env file missing" && exit 1)
	@test -n "$$POSTGRES_PASSWORD" || (echo "❌ POSTGRES_PASSWORD not set" && exit 1)
	@test -n "$$MINIO_ROOT_PASSWORD" || (echo "❌ MINIO_ROOT_PASSWORD not set" && exit 1)
	@test -n "$$FERNET_KEY" || (echo "❌ FERNET_KEY not set" && exit 1)
	@echo "✅ Production checks passed"
