from unittest import mock

from app.main import outdated_products
import datetime


products = [
    {
        "name": "salmon",
        "expiration_date": datetime.date(2022, 2, 2),
        "price": 600
    },
    {
        "name": "chicken",
        "expiration_date": datetime.date(2022, 1, 2),
        "price": 120
    },
    {
        "name": "duck",
        "expiration_date": datetime.date(2022, 2, 1),
        "price": 160
    }
]


@mock.patch("app.main.datetime")
def test_outdated_products(mocked_datetime: mock.MagicMock) -> None:
    mocked_datetime.date.today.return_value = datetime.date(2022, 2, 2)
    assert outdated_products(products) == ["chicken", "duck"]
