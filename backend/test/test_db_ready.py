
from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.main import app

client = TestClient(app)

@patch("app.api.db_ready.engine")
def test_db_ready_success(mock_engine):
    mock_connection = MagicMock()
    mock_engine.connect.return_value.__enter__.return_value = mock_connection

    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "database": "ok",
    }
    mock_connection.execute.assert_called_once()


@patch("app.api.db_ready.engine")
def test_db_ready_failure(mock_engine):
    mock_engine.connect.side_effect = OperationalError(
        statement="SELECT 1",
        params=None,
        orig=Exception("Database unavailable"),
    )

    response = client.get("/ready")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Database unavailable",
    }
