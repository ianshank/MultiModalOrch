from fastapi.testclient import TestClient
from orchestrator.api.server import app

client = TestClient(app)

def test_ingest_text_endpoint():
    response = client.post(
        "/ingest/text",
        json={"content": "API Test", "metadata": {"key": "val"}}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert "segment_id" in data

def test_dispatch_endpoint():
    # First ingest something
    client.post("/ingest/text", json={"content": "Ctx", "metadata": {}})
    
    response = client.post("/dispatch?query=Summarize")
    assert response.status_code == 200
    data = response.json()
    assert data["agent_name"] == "MasterOrchestrator"
