from unittest.mock import Mock, patch

import pytest
from requests.exceptions import RequestException

from src.api_client import fetch_users


@patch("src.api_client.requests.get")
def test_fetch_users(mock_get):

    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "id": 1,
            "name": "John Doe",
            "username": "johndoe",
            "email": "john@example.com",
            "company": {"name": "Test Company"},
        }
    ]

    mock_response.raise_for_status.return_value = None

    mock_get.return_value = mock_response

    users = fetch_users()

    assert len(users) == 1

    assert users[0].name == "John Doe"

    assert users[0].company.name == "Test Company"


@patch("src.api_client.requests.get")
def test_fetch_users_api_error(mock_get):

    mock_get.side_effect = RequestException("Connection error")

    with pytest.raises(RuntimeError):

        fetch_users()
