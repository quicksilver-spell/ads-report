import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    from main import app
    return TestClient(app)


@pytest.fixture
def sample_csv():
    return b"campaign,impressions,clicks,spend,conversions\nCampaign A,10000,500,50000,25\nCampaign B,5000,100,20000,5"


@pytest.fixture
def sample_metrics():
    from models.schemas import AdMetric
    return [
        AdMetric(campaign="Campaign A", impressions=10000, clicks=500, spend=50000, conversions=25),
        AdMetric(campaign="Campaign B", impressions=5000, clicks=100, spend=20000, conversions=0),
    ]
