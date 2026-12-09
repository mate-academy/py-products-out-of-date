from unittest import mock
import pytest
import datetime

from app.main import outdated_products


@pytest.mark.parametrize(
    "products, date, expected",
    [
        (
            [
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
            ],
            datetime.date(2022, 2, 1),
            [

            ]
        ),
        (
            [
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
            ],
            datetime.date(2022, 2, 6),
            [
                "chicken",
                "duck"
            ]
        )

    ]
)
@mock.patch("app.main.datetime.date")
def test_outdated_products(
        mock_date: mock.MagicMock,
        products: list,
        date: datetime.date,
        expected: list
) -> None:
    mock_date.today.return_value = date
    assert outdated_products(products) == expected
