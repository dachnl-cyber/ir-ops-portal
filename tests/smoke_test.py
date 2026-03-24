from incident_ops import create_app

def test_app_starts():
    app = create_app()
    client = app.test_client()
    response = client.get("/login")
    assert response.status_code == 200
