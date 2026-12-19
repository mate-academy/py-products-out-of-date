import datetime

from unittest import mock

from app import main


def test_product_is_outdated() -> None:
    real_date = datetime.date

    with mock.patch("app.main.datetime.date") as mocked_date:
        mocked_date.today.return_value = real_date(2022, 2, 2)

        products = [
            {
                "name": "salmon",
                "expiration_date": real_date(2022, 2, 10),
                "price": 600
            },
            {
                "name": "chicken",
                "expiration_date": real_date(2022, 2, 2),
                "price": 120
            },
            {
                "name": "duck",
                "expiration_date": real_date(2022, 2, 1),
                "price": 160
            }
        ]
        assert main.outdated_products(products) == ["duck"]
