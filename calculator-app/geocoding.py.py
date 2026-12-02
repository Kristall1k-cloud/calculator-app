import pytest
from unittest.mock import patch

@pytest.fixture
def mock_geocoding_response():
    return [
        {
            "lat": "55.7558",
            "lon": "37.6173",
            "display_name": "Moscow, Russia"
        }
    ]

@pytest.fixture
def mock_geocoding_api(mock_geocoding_response):
    with patch("requests.get") as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = mock_geocoding_response
        yield mock_get