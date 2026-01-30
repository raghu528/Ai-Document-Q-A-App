from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "Server running successfully"

def test_chat():
    response = client.post("/chat/", params={"question": "Hello"})
    assert response.status_code == 200
    assert "answer" in response.json()
