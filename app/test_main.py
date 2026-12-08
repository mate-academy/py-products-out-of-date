import datetime
from typing import Any
from unittest.mock import Mock, patch

import pytest

from app import main

YESTERDAY = datetime.date(2022, 2, 1)
TODAY = datetime.date(2022, 2, 2)
TOMORROW = datetime.date(2022, 2, 3)
LONG_AGO = datetime.date(2000, 1, 1)
FAR_FUTURE = datetime.date(2100, 1, 1)


@pytest.mark.parametrize(
    "expiration_date, expected",
    [
        (YESTERDAY, ["milk"]),
        (TODAY, []),
        (TOMORROW, []),
        (datetime.date(2022, 1, 31), ["milk"]),
        (datetime.date(2021, 12, 31), ["milk"]),
        (datetime.date(2022, 3, 2), []),
        (LONG_AGO, ["milk"]),
        (FAR_FUTURE, []),
        (datetime.date.min, ["milk"]),
        (datetime.date.max, []),
    ],
)
@patch("app.main.datetime")
def test_should_compare_expiration_date_with_today(
    mocked_datetime: Mock,
    expiration_date: datetime.date,
    expected: list[str],
) -> None:
    mocked_datetime.date.today.return_value = TODAY
    products = [
        {"name": "milk", "expiration_date": expiration_date, "price": 100},
    ]

    assert main.outdated_products(products) == expected
    mocked_datetime.date.today.assert_called()


@patch("app.main.datetime")
def test_should_return_only_duck_for_readme_example(
    mocked_datetime: Mock,
) -> None:
    mocked_datetime.date.today.return_value = TODAY
    products = [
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

    assert main.outdated_products(products) == ["duck"]


@pytest.mark.parametrize(
    "products, expected",
    [
        ([], []),
        (
            [
                {"name": "fish", "expiration_date": YESTERDAY},
                {"name": "egg", "expiration_date": LONG_AGO},
            ],
            ["fish", "egg"],
        ),
        (
            [
                {"name": "milk", "expiration_date": TODAY},
                {"name": "egg", "expiration_date": TOMORROW},
            ],
            [],
        ),
        (
            [
                {"name": "milk", "expiration_date": TOMORROW},
                {"name": "egg", "expiration_date": YESTERDAY},
                {"name": "bread", "expiration_date": TODAY},
                {"name": "fish", "expiration_date": LONG_AGO},
            ],
            ["egg", "fish"],
        ),
        (
            [
                {"name": "milk", "expiration_date": YESTERDAY},
                {"name": "milk", "expiration_date": YESTERDAY},
            ],
            ["milk", "milk"],
        ),
    ],
)
@patch("app.main.datetime")
def test_should_return_names_of_outdated_products_in_same_order(
    mocked_datetime: Mock,
    products: list[dict],
    expected: list[str],
) -> None:
    mocked_datetime.date.today.return_value = TODAY

    assert main.outdated_products(products) == expected


@patch("app.main.datetime")
def test_should_handle_large_number_of_products(
    mocked_datetime: Mock,
) -> None:
    mocked_datetime.date.today.return_value = TODAY
    products = [
        {
            "name": f"item{number}",
            "expiration_date": YESTERDAY if number % 2 == 0 else TOMORROW,
        }
        for number in range(10000)
    ]

    assert main.outdated_products(products) == [
        f"item{number}" for number in range(0, 10000, 2)
    ]


@pytest.mark.parametrize(
    "products",
    [
        [{"name": "milk"}],
        [{"expiration_date": YESTERDAY}],
        [{}],
    ],
)
@patch("app.main.datetime")
def test_should_raise_key_error_when_product_field_is_missing(
    mocked_datetime: Mock,
    products: list[dict],
) -> None:
    mocked_datetime.date.today.return_value = TODAY

    with pytest.raises(KeyError):
        main.outdated_products(products)


@pytest.mark.parametrize(
    "products",
    [
        None,
        5,
        [None],
        [5],
        ["abc"],
        [{"name": "milk", "expiration_date": "2022-02-01"}],
        [{"name": "milk", "expiration_date": None}],
    ],
)
@patch("app.main.datetime")
def test_should_raise_type_error_for_incorrect_types(
    mocked_datetime: Mock,
    products: Any,
) -> None:
    mocked_datetime.date.today.return_value = TODAY

    with pytest.raises(TypeError):
        main.outdated_products(products)
