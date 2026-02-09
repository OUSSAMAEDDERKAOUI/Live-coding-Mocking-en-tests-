from fastapi.testclient import TestClient
import service as service_module
import main as main_module
from unittest.mock import MagicMock

client = TestClient(main_module.app)


def mock_get_user_name(db, user_id):
    return "Alice"




def mock_get_db():
    
    fake_session = MagicMock()
    return fake_session


def test_read_user(monkeypatch):
    
    main_module.app.dependency_overrides[main_module.get_db] = mock_get_db

    monkeypatch.setattr(service_module, "get_user_name", mock_get_user_name)

    response = client.get("/users/1")

    main_module.app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json() == {"name": "Alice"}
