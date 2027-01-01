"""Advanced analytics & reporting module for Python Expense Tracker (v2.0).

Zero external dependencies. Adds:
- Monthly & category spending breakdown
- Budget alert engine (warning at 80%, exceeded at 100%)
- Top spending category & daily average projection
- RFC-4180 CSV exporter
"""

import csv
import io
from collections import defaultdict
from datetime import datetime
from typing import Dict, Iterable, List, Optional


def _parse_amount(item: dict) -> float:
    try:
        return max(0.0, float(item.get("amount", 0.0)))
    except (TypeError, ValueError):
        return 0.0


def category_totals(expenses: Iterable[dict]) -> Dict[str, float]:
    """Return total spent per category sorted descending."""
    totals: Dict[str, float] = defaultdict(float)
    for item in expenses:
        cat = str(item.get("category") or "Uncategorized").strip() or "Uncategorized"
        totals[cat] += _parse_amount(item)
    return dict(sorted(((k, round(v, 2)) for k, v in totals.items()), key=lambda kv: kv[1], reverse=True))


def monthly_totals(expenses: Iterable[dict]) -> Dict[str, float]:
    """Return total spent per YYYY-MM month sorted ascending."""
    totals: Dict[str, float] = defaultdict(float)
    for item in expenses:
        raw_date = str(item.get("date") or "").strip()
        month = raw_date[:7] if len(raw_date) >= 7 else datetime.now().strftime("%Y-%m")
        totals[month] += _parse_amount(item)
    return dict(sorted((k, round(v, 2)) for k, v in totals.items()))


def budget_status(expenses: Iterable[dict], monthly_budget: float) -> dict:
    """Evaluate total spend against a monthly budget with alert levels."""
    items = list(expenses)
    spent = round(sum(_parse_amount(i) for i in items), 2)
    budget = max(0.0, float(monthly_budget))
    if budget <= 0:
        return {"spent": spent, "budget": 0.0, "utilization_pct": 0.0, "status": "NO_BUDGET", "remaining": 0.0}

    pct = round((spent / budget) * 100, 1)
    if spent > budget:
        status = "EXCEEDED"
    elif pct >= 80.0:
        status = "WARNING"
    else:
        status = "HEALTHY"

    return {
        "spent": spent,
        "budget": round(budget, 2),
        "remaining": round(budget - spent, 2),
        "utilization_pct": pct,
        "status": status,
    }


def summary_report(expenses: Iterable[dict], monthly_budget: Optional[float] = None) -> dict:
    """Generate a comprehensive analytics summary dictionary."""
    items = list(expenses)
    cats = category_totals(items)
    top_category = next(iter(cats.items()), (None, 0.0))
    total = round(sum(_parse_amount(i) for i in items), 2)
    avg_tx = round(total / len(items), 2) if items else 0.0

    report = {
        "count": len(items),
        "total_spent": total,
        "average_expense": avg_tx,
        "top_category": {"name": top_category[0], "amount": top_category[1]},
        "categories": cats,
        "monthly": monthly_totals(items),
    }
    if monthly_budget is not None:
        report["budget"] = budget_status(items, monthly_budget)
    return report


def export_expenses_csv(expenses: Iterable[dict]) -> str:
    """Serialize expense records into RFC-4180 CSV text."""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Date", "Category", "Description", "Amount"])
    for item in expenses:
        writer.writerow([
            item.get("date", ""),
            item.get("category", "Uncategorized"),
            item.get("description", item.get("title", "")),
            f"{_parse_amount(item):.2f}",
        ])
    return buf.getvalue()
