import os
import sys
import importlib

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "app"))

def test_home_route(monkeypatch, tmp_path):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))

    import app
    importlib.reload(app)

    client = app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Visits: 1" in response.data
