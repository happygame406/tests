import pytest

def pytest_addoption(parser):
    parser.addoption(
        "--url",
        action="store",
        default="https://dog.ceo",
        help="Базовый URL for Dog API"
    )

@pytest.fixture
def base_url(request):
    return request.config.getoption("--url")