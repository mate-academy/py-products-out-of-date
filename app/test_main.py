import datetime
import pytest
from app.main import outdated_products


@pytest.mark.parametrize(
    "expiration_date, today_date, expected",
    [
        (datetime.date(2022, 2, 10),
         datetime.date(2022, 2, 10),
         []),
        (datetime.date(2022, 2, 9),
         datetime.date(2022, 2, 10),
         ["milk"]),
        (datetime.date(2022, 2, 11),
         datetime.date(2022, 2, 10),
         []),
    ]
)
def test_outdated_products(
        expiration_date: datetime.date,
        today_date: datetime.date,
        expected: list[str],
        monkeypatch: pytest.MonkeyPatch
) -> None:

    class MockDate(datetime.date):

        @classmethod
        def today(cls) -> datetime.date:
            return today_date
    products = [{"name": "milk",
                "expiration_date": expiration_date}]
    monkeypatch.setattr(
        "app.main.datetime.date", MockDate)
    assert outdated_products(products) == expected
