import pytest
import requests
import logging
from pydantic import BaseModel
from typing import Dict, List

logger = logging.getLogger(__name__)

class BreedListSchema(BaseModel):
    message: Dict[str, List[str]]
    status: str

@pytest.fixture
def proper_api_url(base_url):
    url = base_url.rstrip('/')
    if not url.endswith('/api'):
        url += '/api'
    return url + '/'

@pytest.mark.api
def test_get_all_breeds(proper_api_url):
    logger.info(f"Вызов тестов для сайта: {proper_api_url}")
    url = f"{proper_api_url}breeds/list/all"
    response = requests.get(url)

    assert response.status_code == 200
    data = response.json()
    BreedListSchema(**data)
    assert data['status'] == "success"

@pytest.mark.api
def test_random_image(proper_api_url):
    url = f"{proper_api_url}breeds/image/random"
    response = requests.get(url)

    assert response.status_code == 200
    data = response.json()

    assert "https://images.dog.ceo/breeds/" in data['message']
    assert data['message'].endswith(('.jpg', '.jpeg', '.png'))
    assert data['status'] == "success"

@pytest.mark.api
@pytest.mark.parametrize("breed", [
    "hound",
    pytest.param("invalidbreed", marks=pytest.mark.negative)
])
def test_breed_images(proper_api_url, breed):
    url = f"{proper_api_url}breed/{breed}/images"
    response = requests.get(url)
    if breed == "invalidbreed":
        assert response.status_code == 404
    else:
        assert response.status_code == 200
        assert isinstance(response.json()['message'], list)

@pytest.mark.api
@pytest.mark.parametrize("count", [1, 25, 50])
def test_multiple_random_images(proper_api_url, count):
    url = f"{proper_api_url}breeds/image/random/{count}"
    response = requests.get(url)

    assert response.status_code == 200
    assert len(response.json()['message']) == count

@pytest.mark.api
@pytest.mark.negative
def test_non_existent_method(proper_api_url):
    url = f"{proper_api_url}test/123456789"
    response = requests.get(url)
    assert response.status_code == 404