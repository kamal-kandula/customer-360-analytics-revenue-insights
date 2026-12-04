"""Customer-level order aggregation for lifetime value and channel insights."""
from __future__ import annotations

import math
from collections import defaultdict
from datetime import date
from typing import Any


def validate_records(records: Any) -> list[str]:
    if not isinstance(records, list):
        return ["records must be a list"]
    errors: list[str] = []
    for index, row in enumerate(records):
        if not isinstance(row, dict):
            errors.append(f"record[{index}] must be an object")
            continue
        if not isinstance(row.get("customer_id"), str) or not row["customer_id"].strip():
            errors.append(f"record[{index}].customer_id must be non-empty text")
        try:
            amount = float(row.get("amount"))
        except (TypeError, ValueError):
            errors.append(f"record[{index}].amount must be numeric")
            continue
        if not math.isfinite(amount) or amount < 0:
            errors.append(f"record[{index}].amount must be finite and non-negative")
        if row.get("order_date") is not None:
            try:
                date.fromisoformat(str(row["order_date"]))
            except ValueError:
                errors.append(f"record[{index}].order_date must be YYYY-MM-DD")
    return errors


def analyze(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    errors = validate_records(records)
    if errors:
        raise ValueError("; ".join(errors))
    customers: dict[str, dict[str, Any]] = defaultdict(
        lambda: {"orders": 0, "revenue": 0.0, "channels": set(), "first_order": None, "last_order": None}
    )
    for row in records:
        customer_id = row["customer_id"]
        amount = float(row["amount"])
        customer = customers[customer_id]
        customer["orders"] += 1
        customer["revenue"] += amount
        if row.get("channel"):
            customer["channels"].add(str(row["channel"]))
        order_date = row.get("order_date")
        if order_date and (customer["first_order"] is None or order_date < customer["first_order"]):
            customer["first_order"] = order_date
        if order_date and (customer["last_order"] is None or order_date > customer["last_order"]):
            customer["last_order"] = order_date
    return [
        {
            "customer_id": customer_id,
            "orders": values["orders"],
            "lifetime_revenue": round(values["revenue"], 2),
            "average_order_value": round(values["revenue"] / values["orders"], 2),
            "channels": sorted(values["channels"]),
            "first_order": values["first_order"],
            "last_order": values["last_order"],
        }
        for customer_id, values in sorted(customers.items())
    ]
