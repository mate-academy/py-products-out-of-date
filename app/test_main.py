import datetime

import pytest

from app.main import outdated_products


@pytest.fixture
def today(monkeypatch: pytest.MonkeyPatch) -> None:
    class MockDate(datetime.date):
        @classmethod
        def today(cls) -> datetime.date:
            return cls(2022, 2, 2)

    monkeypatch.setattr(datetime, "date", MockDate)


def test_outdated_products_returns_expired_products(today: None) -> None:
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

    assert outdated_products(products) == ["duck"]


def test_outdated_products_returns_empty_list_when_none_are_expired(
    today: None,
) -> None:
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
    ]

    assert outdated_products(products) == []


def test_outdated_products_includes_only_dates_before_today(
    today: None,
) -> None:
    products = [
        {
            "name": "expired",
            "expiration_date": datetime.date(2022, 2, 1),
            "price": 100,
        },
        {
            "name": "today",
            "expiration_date": datetime.date(2022, 2, 2),
            "price": 200,
        },
        {
            "name": "future",
            "expiration_date": datetime.date(2022, 2, 3),
            "price": 300,
        },
    ]

    assert outdated_products(products) == ["expired"]


def test_outdated_products_with_empty_list(today: None) -> None:
    assert outdated_products([]) == []


def test_outdated_products_returns_names_in_original_order(
    today: None,
) -> None:
    products = [
        {
            "name": "duck",
            "expiration_date": datetime.date(2022, 2, 1),
            "price": 160,
        },
        {
            "name": "salmon",
            "expiration_date": datetime.date(2022, 2, 10),
            "price": 600,
        },
        {
            "name": "beef",
            "expiration_date": datetime.date(2022, 1, 30),
            "price": 250,
        },
    ]

    assert outdated_products(products) == ["duck", "beef"]
