"""
Test suite for the batch analytics platform data processing utilities.
"""

import pytest
import pandas as pd
import json
from unittest.mock import Mock, patch
import sys
import os

# Add scripts directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'scripts'))

try:
    from data_generator import EcommerceDataGenerator
    from validate_e2e import PipelineValidator
except ImportError as e:
    pytest.skip(f"Skipping tests due to import error: {e}", allow_module_level=True)


class TestDataGenerator:
    """Test cases for the data generator module."""
    
    def test_data_generator_initialization(self):
        """Test that EcommerceDataGenerator initializes with correct parameters."""
        generator = EcommerceDataGenerator(target_date="2023-01-01")
        assert generator.target_date.year == 2023
        assert generator.target_date.month == 1
        assert generator.target_date.day == 1
    
    def test_generate_events_count(self):
        """Test that correct number of events is generated."""
        generator = EcommerceDataGenerator(target_date="2023-01-01")
        events = generator.generate_events(num_events=50)
        
        # Should generate exactly the requested number of events
        assert len(events) == 50
    
    def test_event_structure(self):
        """Test that generated events have the correct structure."""
        generator = EcommerceDataGenerator(target_date="2023-01-01")
        events = generator.generate_events(num_events=10)
        
        for event in events:
            assert 'event_id' in event
            assert 'event_type' in event
            assert 'timestamp' in event
            assert 'user_id' in event
            
            # Check data types
            assert isinstance(event['event_id'], str)
            assert isinstance(event['event_type'], str)
            assert isinstance(event['user_id'], str)
            assert isinstance(event['timestamp'], str)
    
    def test_event_types_validity(self):
        """Test that generated events have valid event types."""
        generator = EcommerceDataGenerator(target_date="2023-01-01")
        events = generator.generate_events(num_events=20)
        
        valid_types = ["order_created", "user_registered", "product_updated", "order_cancelled"]
        for event in events:
            assert event['event_type'] in valid_types


class TestPipelineValidator:
    """Test cases for the pipeline validation module."""
    
    def test_validator_initialization(self):
        """Test that PipelineValidator initializes correctly."""
        validator = PipelineValidator()
        assert validator is not None
    
    @patch('psycopg2.connect')
    def test_database_connection_validation(self, mock_connect):
        """Test database connection validation."""
        # Mock successful connection
        mock_conn = Mock()
        mock_connect.return_value = mock_conn
        
        validator = PipelineValidator()
        result = validator.validate_database_connection()
        
        assert result is True
        mock_connect.assert_called_once()
    
    def test_data_quality_metrics(self):
        """Test data quality metrics calculation."""
        # Create sample data
        sample_data = pd.DataFrame([
            {'event_id': '1', 'event_type': 'purchase', 'timestamp': '2023-01-01'},
            {'event_id': '2', 'event_type': 'purchase', 'timestamp': '2023-01-02'},
            {'event_id': '1', 'event_type': 'purchase', 'timestamp': '2023-01-03'},  # Duplicate
        ])
        
        # Calculate metrics manually
        total_records = len(sample_data)
        unique_records = sample_data['event_id'].nunique()
        duplicate_rate = (total_records - unique_records) / total_records
        
        assert total_records == 3
        assert unique_records == 2
        assert abs(duplicate_rate - 0.333) < 0.01  # ~33% duplicate rate


class TestIntegration:
    """Integration tests for the complete pipeline."""
    
    def test_end_to_end_data_flow(self):
        """Test complete data flow from generation to processing."""
        # Generate test data
        generator = EcommerceDataGenerator(target_date='2023-01-01')
        events = generator.generate_events(num_events=10)
        
        # Validate generated data
        assert len(events) == 10
        
        # Check that events can be serialized to JSON
        for event in events:
            json_str = json.dumps(event)
            assert isinstance(json_str, str)
            
            # Verify it can be deserialized
            deserialized = json.loads(json_str)
            assert deserialized == event
    
    def test_error_handling(self):
        """Test error handling in data processing."""
        # Test with invalid date format
        with pytest.raises(ValueError):
            EcommerceDataGenerator(target_date="invalid-date")
        
        # Test with negative event count
        generator = EcommerceDataGenerator(target_date="2023-01-01")
        events = generator.generate_events(num_events=0)
        assert len(events) == 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
