import pytest

from utils.api_client import APIClient
from utils.config_reader import ConfigReader


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.release
def test_public_api_health_for_release_gate():
    config = ConfigReader.get_config()
    client = APIClient(config["api"]["base_url"])

    response, response_time = client.get("posts/1")

    assert response.status_code == 200, f"Unexpected status code: {response.status_code}"
    assert response_time < 10000, f"API response time too high: {response_time} ms"

    response_json = response.json()

    assert "userId" in response_json, "userId key not found in API response"
    assert "id" in response_json, "id key not found in API response"
    assert "title" in response_json, "title key not found in API response"
    assert "body" in response_json, "body key not found in API response"
