from app import app


def test_index():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"CyberTools" in response.data


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json()["database"] == "ok"


def test_tools():
    response = app.test_client().get("/api/tools")
    assert response.status_code == 200
    assert len(response.get_json()) >= 5
    assert any(
        tool["name"] == "Nmap"
        for tool in response.get_json()
    )
