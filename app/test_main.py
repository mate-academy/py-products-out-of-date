import datetime
from unittest.mock import patch

from app import main


def test_outdated_products() -> None:
    today = datetime.date.today()  # до входа в with patch(...)
    yesterday = today - datetime.timedelta(days=1)
    future = today + datetime.timedelta(days=8)
    products = [
        {"name": "salmon", "expiration_date": future, "price": 600},
        {"name": "chicken", "expiration_date": today, "price": 120},
        {"name": "duck", "expiration_date": yesterday, "price": 160}, ]
    with patch("app.main.datetime.date", wraps=datetime.date) as mock_date:
        mock_date.today.return_value = today
        assert main.outdated_products(products) == ["duck"]
