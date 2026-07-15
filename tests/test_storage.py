import json
from pathlib import Path
from unittest.mock import patch

from src.models import Customer
from src.storage import save_customers


def test_save_customers(tmp_path: Path) -> None:
    output_file = tmp_path / "test_customers.json"

    customer = Customer(
        id=1,
        customer_name="JOHN DOE",
        email="john@example.com",
        company="Test Company",
        status="active",
    )

    customers = [customer]

    with patch("src.storage.OUTPUT_FILE", output_file):
        save_customers(customers)

    with output_file.open(
        "r",
        encoding="utf-8",
    ) as file:
        data = json.load(file)

    assert len(data) == 1
    assert data[0]["customer_name"] == "JOHN DOE"
