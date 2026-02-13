# Tests for Batch Analytics Platform

This directory contains the test suite for the batch analytics platform.

## Test Structure

- `test_data_processing.py` - Tests for data generation and validation logic
- `test_dbt_models.py` - Tests for dbt transformation models (future)
- `test_airflow_dags.py` - Tests for Airflow DAG definitions (future)

## Running Tests

### Local Testing

```bash
# Install test dependencies
pip install -e ".[dev]"

# Run all tests
pytest

# Run with coverage
pytest --cov=scripts --cov-report=html

# Run specific test file
pytest tests/test_data_processing.py

# Run with verbose output
pytest -v
```

### Docker Testing

```bash
# Run tests in Docker container
make test

# Run tests with coverage in Docker
docker exec analytics_airflow pytest /app/tests/ --cov=scripts
```

## Test Coverage

The test suite aims for >80% code coverage on critical components:

- Data generation logic
- Data validation and quality checks
- Error handling
- Integration points

## Adding New Tests

When adding new functionality:

1. Create corresponding test functions
2. Follow the naming convention `test_*`
3. Include both positive and negative test cases
4. Add integration tests where appropriate
5. Update this README if adding new test files

## Test Data

Tests use synthetic data generation and do not require external dependencies.
All test data is created in-memory and cleaned up automatically.
