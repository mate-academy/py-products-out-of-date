import pytest
import datetime

from unittest import mock

from app.main import outdated_products


@pytest.mark.parametrize(
    "today_date, products, expected",
    [
        (
            datetime.date(2022, 2, 2),
            [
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
            ],
            ["duck"],
        ),
        (
            datetime.date(2022, 2, 2),
            [
                {
                    "name": "today_product",
                    "expiration_date": datetime.date(2022, 2, 2),
                    "price": 100,
                },
            ],
            [],
        ),
        (
            datetime.date(2022, 2, 2),
            [
                {
                    "name": "yesterday_product",
                    "expiration_date": datetime.date(2022, 2, 1),
                    "price": 100,
                },
                {
                    "name": "today_product",
                    "expiration_date": datetime.date(2022, 2, 2),
                    "price": 100,
                },
                {
                    "name": "tomorrow_product",
                    "expiration_date": datetime.date(2022, 2, 3),
                    "price": 100,
                },
            ],
            ["yesterday_product"],
        ),
        (
            datetime.date(2022, 2, 2),
            [],
            [],
        ),
    ],
)
def test_outdated_products(
    today_date: datetime.date,
    products: list[dict[str, str]],
    expected: list[str],
) -> None:
    mocked_date = mock.Mock()
    mocked_date.today.return_value = today_date

    with mock.patch("app.main.datetime.date", mocked_date):
        assert outdated_products(products) == expected
