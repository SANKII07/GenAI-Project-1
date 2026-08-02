from fastapi.testclient import TestClient  # noqa: I001
from enterprise_ai.api.main import app

client = TestClient(app)

def test_health_endpoint() -> None:
    response = client.get("/health")  # noqa: F841

    assert ...

