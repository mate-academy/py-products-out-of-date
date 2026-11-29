import datetime
from collections.abc import Generator
from unittest import mock

import pytest

from app.main import outdated_products


@pytest.fixture
def mock_datetime_date_today() -> Generator[mock.MagicMock, None, None]:
    with mock.patch("app.main.datetime.date") as mock_date:
        yield mock_date.today


@pytest.fixture
def create_products() -> list[dict]:
    return [
        {
            "name": "salmon",
            "expiration_date": datetime.date(2022, 2, 10),
            "price": 600,
        },
        {
            "name": "chicken",
            "expiration_date": datetime.date(2022, 2, 5),
            "price": 120,
        },
        {
            "name": "duck",
            "expiration_date": datetime.date(2022, 2, 1),
            "price": 160,
        },
    ]


@pytest.mark.parametrize(
    "date, expected",
    [
        (datetime.date(2022, 1, 31), []),
        (datetime.date(2022, 2, 1), []),
        (datetime.date(2022, 2, 2), ["duck"]),
        (datetime.date(2022, 2, 5), ["duck"]),
        (datetime.date(2022, 2, 6), ["chicken", "duck"]),
        (datetime.date(2022, 2, 10), ["chicken", "duck"]),
        (datetime.date(2022, 2, 11), ["salmon", "chicken", "duck"]),
    ],
)
def test_outdated_products(
    create_products: list[dict],
    mock_datetime_date_today: mock.MagicMock,
    date: datetime.date,
    expected: list[str],
) -> None:
    mock_datetime_date_today.return_value = date

    assert outdated_products(create_products) == expected
