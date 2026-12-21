import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "portfolio.csv"
STARTING_CAPITAL = 100_000

rows = []
with CSV_PATH.open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        allocation = float(row["planned_allocation_inr"])
        price = float(row["illustrative_price_inr"])
        quantity = int(allocation // price)
        invested = quantity * price
        rows.append({
            "company": row["company"],
            "allocation": allocation,
            "price": price,
            "quantity": quantity,
            "invested": invested,
            "unused": allocation - invested,
        })

total_allocated = sum(r["allocation"] for r in rows)
total_invested = sum(r["invested"] for r in rows)
cash_left = STARTING_CAPITAL - total_invested

print("VIRTUAL PORTFOLIO — ILLUSTRATIVE PRICE INPUTS")
print("-" * 92)
print(f'{"Company":30} {"Price":>12} {"Shares":>8} {"Invested":>15} {"Allocation left":>17}')
for r in rows:
    print(f'{r["company"][:30]:30} {r["price"]:12,.2f} {r["quantity"]:8d} '
          f'{r["invested"]:15,.2f} {r["unused"]:17,.2f}')

print("-" * 92)
print(f"Planned allocations: ₹{total_allocated:,.2f}")
print(f"Actual amount invested: ₹{total_invested:,.2f}")
print(f"Cash remaining: ₹{cash_left:,.2f}")

print("\nIllustrative return scenarios (not forecasts):")
for change in (-0.10, 0.05, 0.10):
    value = total_invested * (1 + change) + cash_left
    pnl = value - STARTING_CAPITAL
    print(f"{change:+.0%} on invested shares -> value ₹{value:,.2f}; "
          f"P/L ₹{pnl:,.2f} ({pnl / STARTING_CAPITAL:+.2%})")

print("\nNote: Prices are illustrative. Costs, taxes and dividends are excluded.")
