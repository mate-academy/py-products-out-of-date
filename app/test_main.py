import datetime
import pytest
from unittest.mock import patch
from app import main


@pytest.mark.parametrize(
    "products, expected",
    [
        ([], []),
        (
            [
                {
                    "name": "Milk",
                    "expiration_date": datetime.date(2026, 12, 23),
                },
            ],
            ["Milk"],
        ),
        (
            [
                {
                    "name": "yogurt",
                    "expiration_date": datetime.date(2026, 12, 27),
                },
            ],
            [],
        ),
        (
            [
                {
                    "name": "Milk",
                    "expiration_date": datetime.date(2026, 12, 27),
                },
                {
                    "name": "Cheese",
                    "expiration_date": datetime.date(2026, 12, 20),
                },
            ],
            ["Cheese"],
        ),
        (
            [
                {
                    "name": "Milk",
                    "expiration_date": datetime.date(2026, 12, 20),
                },
                {
                    "name": "Meet",
                    "expiration_date": datetime.date(2026, 12, 20),
                },
                {
                    "name": "Bread",
                    "expiration_date": datetime.date(2026, 12, 20),
                },
            ],
            ["Milk", "Meet", "Bread"],
        ),
        (
            [
                {
                    "name": "Sausage",
                    "expiration_date": datetime.date(2026, 12, 24),
                },
            ],
            ["Sausage"],
        ),
        (
            [
                {
                    "name": "tart",
                    "expiration_date": datetime.date(2026, 12, 25),
                },
            ],
            [],
        ),
    ],
    ids=[
        "empty_list",
        "expired_product",
        "valid_product",
        "mixed_products",
        "all_expired_products",
        "expired_yesterday",
        "expires_today",
    ],
)
def test_outdated_products(products: list[dict], expected: list[str]) -> None:
    today = datetime.date(2026, 12, 25)
    with patch("app.main.datetime.date") as mock_datetime_data:
        mock_datetime_data.today.return_value = today
        assert main.outdated_products(products) == expected
