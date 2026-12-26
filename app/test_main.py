import datetime
from unittest.mock import patch

import pytest

from app.main import outdated_products


def product(name: str, expiration: datetime.date) -> dict:
    return {"name": name, "expiration_date": expiration}


@pytest.mark.parametrize(
    "products,expected",
    [
        ([], []),
        (
            [product("Milk", datetime.date(2022, 2, 1))],
            ["Milk"],
        ),
        (
            [product("Milk", datetime.date(2022, 2, 2))],
            [],
        ),
        (
            [product("Milk", datetime.date(2022, 2, 3))],
            [],
        ),
        (
            [
                product("Milk", datetime.date(2022, 1, 31)),
                product("Bread", datetime.date(2022, 2, 2)),
                product("Eggs", datetime.date(2022, 2, 5)),
                product("Cheese", datetime.date(2021, 12, 31)),
            ],
            ["Milk", "Cheese"],
        ),
    ],
)
def test_outdated_products(
    products: list, expected: list
) -> None:
    with patch("app.main.datetime") as mock_datetime:
        mock_datetime.date.today.return_value = datetime.date(
            2022, 2, 2
        )
        assert outdated_products(products) == expected
