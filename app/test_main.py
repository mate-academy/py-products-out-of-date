import datetime
from unittest import mock
import pytest

from app import main


PRODUCTS = [
    {
        "name": "milk",
        "expiration_date": datetime.date(2022, 2, 2),
        "price": 60
    },
    {
        "name": "eggs",
        "expiration_date": datetime.date(2022, 2, 3),
        "price": 120
    },
    {
        "name": "bread",
        "expiration_date": datetime.date(2022, 2, 1),
        "price": 160
    }
]


def test_should_return_names_of_outdated_products() -> None:
    products = [
        {
            "name": "salmon",
            "expiration_date": datetime.date(2022, 2, 10),
            "price": 600
        },
        {
            "name": "chicken",
            "expiration_date": datetime.date(2022, 2, 5),
            "price": 120
        },
        {
            "name": "duck",
            "expiration_date": datetime.date(2022, 2, 1),
            "price": 160
        }
    ]
    with mock.patch("app.main.datetime") as mock_datetime:
        mock_datetime.date.today.return_value = datetime.date(2022, 2, 2)
        assert main.outdated_products(products) == ["duck"]


@pytest.mark.parametrize(
    "today, expected",
    [
        (datetime.date(2022, 1, 31), []),
        (datetime.date(2022, 2, 1), []),
        (datetime.date(2022, 2, 2), ["bread"]),
        (datetime.date(2022, 2, 3), ["milk", "bread"]),
        (datetime.date(2022, 2, 4), ["milk", "eggs", "bread"])
    ]
)
def test_should_return_names_of_products_expired_before_given_date(
        today: datetime.date,
        expected: list
) -> None:
    with mock.patch("app.main.datetime") as mock_datetime:
        mock_datetime.date.today.return_value = today
        assert main.outdated_products(PRODUCTS) == expected


def test_should_return_empty_list_when_there_are_no_products() -> None:
    assert main.outdated_products([]) == []
