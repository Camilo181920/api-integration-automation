import requests

from src.config import API_BASE_URL, REQUEST_TIMEOUT, USERS_ENDPOINT
from src.models import User
from src.utils import setup_logger

logger = setup_logger()


def fetch_users() -> list[User]:
    """
    Fetch users from the external REST API.

    Returns:
        list[User]: Validated users.

    Raises:
        RuntimeError: If the request fails.
    """

    url = f"{API_BASE_URL}{USERS_ENDPOINT}"

    logger.info("Fetching users from external API")

    try:
        response = requests.get(
            url,
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        data = response.json()

        users = [User.model_validate(user) for user in data]

        logger.info(
            "Retrieved %s users",
            len(users),
        )

        return users

    except requests.RequestException as exc:

        logger.exception(
            "Failed to fetch users",
        )

        error_message = "Unable to retrieve data " "from external API."

        raise RuntimeError(error_message) from exc
