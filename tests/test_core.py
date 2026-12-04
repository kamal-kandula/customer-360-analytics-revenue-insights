import pytest

from customer_360_analytics_revenue_insights import core


def test_customer_rollup_calculates_revenue_aov_channels_and_dates():
    rows = [
        {"customer_id": "c1", "amount": 30, "channel": "web", "order_date": "2026-01-03"},
        {"customer_id": "c1", "amount": 10, "channel": "store", "order_date": "2026-01-01"},
        {"customer_id": "c2", "amount": 5, "channel": "web", "order_date": "2026-01-02"},
    ]
    result = core.analyze(rows)
    customer = result[0]
    assert customer["customer_id"] == "c1"
    assert customer["orders"] == 2
    assert customer["lifetime_revenue"] == 40
    assert customer["average_order_value"] == 20
    assert customer["channels"] == ["store", "web"]
    assert customer["first_order"] == "2026-01-01"
    assert customer["last_order"] == "2026-01-03"


@pytest.mark.parametrize("amount", [-1, float("nan"), float("inf"), "bad"])
def test_invalid_amounts_are_rejected(amount):
    assert core.validate_records([{"customer_id": "c1", "amount": amount}])


def test_invalid_order_date_is_rejected():
    assert core.validate_records([{"customer_id": "c1", "amount": 1, "order_date": "not-a-date"}])


def test_non_object_rows_are_rejected():
    assert core.validate_records([None]) == ["record[0] must be an object"]


def test_empty_input():
    assert core.analyze([]) == []


def test_repository_sample_data_matches_customer_order_contract():
    import json
    from pathlib import Path

    sample_path = Path(__file__).parents[1] / "data" / "sample.json"
    rows = json.loads(sample_path.read_text(encoding="utf-8"))
    assert not core.validate_records(rows)
    assert all("amount" in row and "order_value" not in row for row in rows)
