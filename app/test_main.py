import datetime

from freezegun import freeze_time

import app.main as main


products = ([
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
])


@freeze_time("2022-01-31")
def test_all_products_is_actual() -> None:
    assert main.outdated_products(products) == []


@freeze_time("2022-02-02")
def test_duck_is_outdated() -> None:
    assert main.outdated_products(products) == ["duck"]


@freeze_time("2022-02-11")
def test_all_product_is_outdated() -> None:
    assert main.outdated_products(products) == ["salmon", "chicken", "duck"]


@freeze_time("2022-02-01")
def test_expiration_day_today_is_not_outdated() -> None:
    assert main.outdated_products(products) == []
