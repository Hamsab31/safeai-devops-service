from app import create_app


def test_health_returns_ok():
    client = create_app().test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_info_returns_service_metadata(monkeypatch):
    monkeypatch.setenv("SERVICE_NAME", "test-service")
    monkeypatch.setenv("SERVICE_VERSION", "2.3.4")
    client = create_app().test_client()

    response = client.get("/api/info")
    data = response.get_json()

    assert response.status_code == 200
    assert data["service"] == "test-service"
    assert data["version"] == "2.3.4"
    assert data["description"]
