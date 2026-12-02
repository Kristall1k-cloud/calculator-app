from src.geocoding import get_coordinates
from tests.fixtures.geocoding import mock_geocoding_api

def test_get_coordinates_success(mock_geocoding_api):
    lat, lon = get_coordinates("Moscow")
    assert lat == "55.7558"
    assert lon == "37.6173"

def test_get_coordinates_not_found(mock_geocoding_api):
    mock_geocoding_api.return_value.json.return_value = []
    lat, lon = get_coordinates("UnknownCity")
    assert lat is None
    assert lon is None