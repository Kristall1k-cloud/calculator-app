import pytest
from unittest.mock import patch

@pytest.fixture
def mock_forecast_response():
    return {
        "location": {"name": "Moscow", "region": "Moscow City"},
        "current": {
            "temp_c": 22.0,
            "condition": {"text": "Sunny"},
            "humidity": 45
        }
    }

@pytest.fixture
def mock_forecast_api(mock_forecast_response):
    with patch("requests.get") as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = mock_forecast_response
        yield mock_get