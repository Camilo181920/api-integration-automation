import json

from src.config import OUTPUT_DIR, OUTPUT_FILE
from src.models import Customer
from src.utils import setup_logger

logger = setup_logger()


def save_customers(customers: list[Customer]) -> str:
    """
    Save transformed customers into JSON file.

    Args:
        customers: List of customer models.

    Returns:
        str: Generated file path.
    """

    logger.info(
        "Saving %s customers",
        len(customers),
    )

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    data = [customer.model_dump() for customer in customers]

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False,
        )

    logger.info(
        "Customers exported successfully: %s",
        OUTPUT_FILE,
    )

    return str(OUTPUT_FILE)


def load_customers() -> list[dict]:
    """
    Load customers from JSON storage.

    Returns:
        list[dict]: Stored customers.
    """

    if not OUTPUT_FILE.exists():

        logger.warning("Customer file does not exist")

        return []

    with open(
        OUTPUT_FILE,
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)
