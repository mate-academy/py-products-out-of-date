from unittest import mock
import pytest
import datetime
from app.main import outdated_products


@pytest.mark.parametrize(
    "products, expected",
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
                },
                {
                    "name": "beef",
                    "expiration_date": datetime.date(2022, 2, 2),
                    "price": 150
                }
            ],
            ["duck"]
        )
    ]
)
def test_if_the_function_works_correctly(
        products: list, expected: list) -> None:
    today = datetime.date(2022, 2, 2)
    with mock.patch("app.main.datetime.date") as mocked_date:
        mocked_date.today.return_value = today
        assert outdated_products(products) == expected
