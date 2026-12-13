from app import app


def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert "приложение работает" in response.get_data(as_text=True)


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_services_by_model():
    client = app.test_client()
    response = client.get("/services/paas")
    assert response.status_code == 200
    assert "Google App Engine" in response.get_json()["PaaS"]


def test_unknown_model_returns_404():
    client = app.test_client()
    response = client.get("/services/xaas")
    assert response.status_code == 404
    assert "error" in response.get_json()
