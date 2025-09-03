import os
import tempfile
import shutil
from pathlib import Path
from typing import Dict, Any

import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file for tests."""
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.write_text("test content")
    return temp_file_path


@pytest.fixture
def mock_env_vars(monkeypatch):
    """Fixture to provide mock environment variables."""
    test_env = {
        "TEST_API_KEY": "test_key_123",
        "TEST_API_URL": "https://test.api.com",
        "TEST_DEBUG": "true"
    }
    
    for key, value in test_env.items():
        monkeypatch.setenv(key, value)
    
    return test_env


@pytest.fixture
def sample_config():
    """Provide sample configuration for tests."""
    return {
        "api_key": "test_key",
        "base_url": "https://api.example.com",
        "timeout": 30,
        "retry_count": 3,
        "debug": False
    }


@pytest.fixture
def mock_api_response():
    """Mock API response data."""
    return {
        "status": "success",
        "code": 200,
        "data": {
            "id": "123",
            "name": "test_item",
            "created_at": "2023-01-01T00:00:00Z"
        },
        "message": "Operation completed successfully"
    }


@pytest.fixture
def mock_error_response():
    """Mock API error response data."""
    return {
        "status": "error",
        "code": 400,
        "data": None,
        "message": "Invalid request parameters"
    }


@pytest.fixture(scope="session")
def test_data_dir():
    """Path to test data directory."""
    return Path(__file__).parent / "data"


@pytest.fixture
def sample_json_data():
    """Sample JSON data for testing."""
    return {
        "users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"}
        ],
        "metadata": {
            "total": 2,
            "page": 1,
            "per_page": 10
        }
    }


@pytest.fixture
def mock_file_content():
    """Mock file content for testing file operations."""
    return "Line 1\nLine 2\nLine 3\n"


@pytest.fixture(autouse=True)
def clean_environment():
    """Clean up environment after each test."""
    yield
    # Cleanup code can be added here if needed


@pytest.fixture
def mock_datetime(mocker):
    """Mock datetime for consistent testing."""
    mock_dt = mocker.patch('datetime.datetime')
    mock_dt.now.return_value = mocker.MagicMock()
    mock_dt.now.return_value.isoformat.return_value = "2023-01-01T12:00:00"
    return mock_dt


@pytest.fixture
def captured_logs(caplog):
    """Capture and return logs for testing."""
    yield caplog
    caplog.clear()