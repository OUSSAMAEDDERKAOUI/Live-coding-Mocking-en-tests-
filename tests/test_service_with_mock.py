from unittest.mock import MagicMock
from service import get_user_name
from models import User

def test_get_user_name_with_mock():
    mock_session = MagicMock()
    fake_user = User(id=1, name="Alice")

    mock_session.query().filter().first.return_value = fake_user

    result = get_user_name(mock_session, 1)

    assert result == "Alice"
    mock_session.query.assert_called_once()
