# Customer 360 Analytics & Revenue Insights

A deterministic customer-level order rollup that calculates lifetime revenue, average order value, channel history, and first/last order dates.

## Implemented

- Validate customer IDs, order amounts, and optional ISO dates.
- Aggregate order count and revenue by customer.
- Calculate average order value and first/last observed order dates.
- Preserve distinct sales channels per customer.
- Expose the aggregation through FastAPI with contract tests.

Identity resolution across source systems, PostgreSQL persistence, Tableau dashboards, and a production Olist data integration are not implemented. Customer IDs are assumed to be already conformed in the input records.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
```

## Run the API

```bash
uvicorn customer_360_analytics_revenue_insights.api:app --reload
```

Open http://127.0.0.1:8000/docs.

## Scope

This is an in-memory analytical aggregation over caller-supplied orders. It does not perform entity matching, deduplication across source systems, currency conversion, or PII governance. Example data is synthetic.

## License

MIT