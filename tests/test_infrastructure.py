"""
Infrastructure validation tests to ensure the testing setup is working correctly.
"""
import os
import sys
from pathlib import Path

import pytest


class TestInfrastructure:
    """Test the testing infrastructure setup."""
    
    def test_pytest_is_working(self):
        """Basic test to verify pytest is functioning."""
        assert True
    
    def test_python_version(self):
        """Verify Python version compatibility."""
        assert sys.version_info >= (3, 8), "Python 3.8+ is required"
    
    def test_project_structure(self):
        """Verify the project structure is correct."""
        project_root = Path(__file__).parent.parent
        
        # Check main directories exist
        assert (project_root / "code").exists(), "code directory should exist"
        assert (project_root / "tests").exists(), "tests directory should exist"
        assert (project_root / "tests" / "unit").exists(), "tests/unit directory should exist"
        assert (project_root / "tests" / "integration").exists(), "tests/integration directory should exist"
        
        # Check configuration files
        assert (project_root / "pyproject.toml").exists(), "pyproject.toml should exist"
        assert (project_root / ".gitignore").exists(), ".gitignore should exist"
    
    def test_fixtures_available(self, temp_dir, sample_config, mock_api_response):
        """Test that shared fixtures are available and working."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test sample_config fixture
        assert isinstance(sample_config, dict)
        assert "api_key" in sample_config
        
        # Test mock_api_response fixture
        assert isinstance(mock_api_response, dict)
        assert mock_api_response["status"] == "success"
    
    def test_environment_isolation(self, mock_env_vars):
        """Test that environment variables can be mocked."""
        assert os.getenv("TEST_API_KEY") == "test_key_123"
        assert os.getenv("TEST_API_URL") == "https://test.api.com"
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that custom markers are working."""
        assert True
    
    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration marker is working."""
        assert True
    
    def test_mock_functionality(self, mocker):
        """Test that pytest-mock is working correctly."""
        # Mock a simple function call
        mock_func = mocker.Mock(return_value="mocked_result")
        result = mock_func("test_arg")
        
        assert result == "mocked_result"
        mock_func.assert_called_once_with("test_arg")
    
    def test_temp_file_fixture(self, temp_file):
        """Test that temporary file fixture works."""
        assert temp_file.exists()
        assert temp_file.read_text() == "test content"
    
    def test_code_directory_accessible(self):
        """Test that the code directory is accessible for imports."""
        project_root = Path(__file__).parent.parent
        code_dir = project_root / "code"
        
        assert code_dir.exists()
        # Check if we can list Python files in the code directory
        python_files = list(code_dir.glob("*.py"))
        assert len(python_files) > 0, "Should have Python files in code directory"


@pytest.mark.slow
def test_slow_operation():
    """Example of a slow test that can be skipped with markers."""
    import time
    time.sleep(0.1)  # Simulate slow operation
    assert True