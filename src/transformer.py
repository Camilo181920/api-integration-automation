from src.models import Customer, User
from src.utils import setup_logger

logger = setup_logger()


def transform_user(user: User) -> Customer:
    """
    Transform external API user data into internal customer format.

    Args:
        user: Validated external user.

    Returns:
        Customer: Internal customer model.
    """

    logger.info("Transforming user: %s", user.id)

    customer = Customer(
        id=user.id,
        customer_name=user.name.upper(),
        email=user.email,
        company=user.company.name,
        status="active",
    )

    return customer


def transform_users(users: list[User]) -> list[Customer]:
    """
    Transform a list of users.

    Args:
        users: List of validated users.

    Returns:
        List of transformed customers.
    """

    logger.info("Transforming %s users", len(users))

    customers = [transform_user(user) for user in users]

    logger.info(
        "Transformation completed: %s customers",
        len(customers),
    )

    return customers
