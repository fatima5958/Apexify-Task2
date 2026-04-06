"""
Task 2: Stock Portfolio Tracker
Apexcify Technologys Internship
--------------------------------
Calculates total investment value based on hardcoded stock prices.
Results can optionally be saved to a .csv or .txt file.
"""

import csv
import os
from datetime import datetime

# ─────────────────────────────────────────────
# Hardcoded stock price dictionary (USD)
# ─────────────────────────────────────────────
STOCK_PRICES = {
    "AAPL":  178.72,   # Apple Inc.
    "TSLA":  248.50,   # Tesla Inc.
    "GOOGL": 175.30,   # Alphabet Inc.
    "MSFT":  415.60,   # Microsoft Corp.
    "AMZN":  185.20,   # Amazon.com Inc.
    "META":  505.90,   # Meta Platforms Inc.
    "NVDA":  875.40,   # NVIDIA Corp.
    "NFLX":  635.10,   # Netflix Inc.
    "BABA":   78.30,   # Alibaba Group
    "UBER":   72.50,   # Uber Technologies
}


def display_available_stocks() -> None:
    """Print a formatted table of all available stocks."""
    print("\n" + "="*52)
    print("        Apexcify Technologys — Stock Tracker")
    print("="*52)
    print(f"  {'Symbol':<8} {'Company / Price (USD)':>38}")
    print("─"*52)
    labels = {
        "AAPL": "Apple Inc.", "TSLA": "Tesla Inc.", "GOOGL": "Alphabet Inc.",
        "MSFT": "Microsoft Corp.", "AMZN": "Amazon.com Inc.",
        "META": "Meta Platforms Inc.", "NVDA": "NVIDIA Corp.",
        "NFLX": "Netflix Inc.", "BABA": "Alibaba Group", "UBER": "Uber Technologies",
    }
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<8} {labels.get(symbol, ''):<28} ${price:>8.2f}")
    print("="*52)


def get_portfolio_from_user() -> dict:
    """Prompt user to enter stock symbols and quantities."""
    portfolio = {}
    print("\nEnter your stock holdings (type 'done' to finish):")
    while True:
        symbol = input("  Stock symbol (e.g. AAPL): ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print(f"  ⚠  '{symbol}' is not in our price list. Available: {', '.join(STOCK_PRICES.keys())}")
            continue
        try:
            qty = int(input(f"  Quantity of {symbol}: ").strip())
            if qty <= 0:
                print("  ⚠  Quantity must be a positive integer.")
                continue
        except ValueError:
            print("  ⚠  Please enter a valid integer.")
            continue

        if symbol in portfolio:
            portfolio[symbol] += qty
        else:
            portfolio[symbol] = qty

    return portfolio


def calculate_portfolio(portfolio: dict) -> list:
    """Return a list of rows with symbol, qty, price, and total."""
    rows = []
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        total = price * qty
        rows.append({
            "Symbol":    symbol,
            "Quantity":  qty,
            "Price_USD": price,
            "Total_USD": round(total, 2),
        })
    return rows


def display_portfolio_summary(rows: list) -> float:
    """Display a formatted portfolio summary and return grand total."""
    print("\n" + "="*58)
    print("              PORTFOLIO SUMMARY")
    print("="*58)
    print(f"  {'Symbol':<8} {'Qty':>5}  {'Price':>10}  {'Total Value':>12}")
    print("─"*58)

    grand_total = 0.0
    for r in rows:
        print(f"  {r['Symbol']:<8} {r['Quantity']:>5}  ${r['Price_USD']:>9.2f}  ${r['Total_USD']:>11.2f}")
        grand_total += r["Total_USD"]

    print("─"*58)
    print(f"  {'GRAND TOTAL':>38}  ${grand_total:>11.2f}")
    print("="*58)
    return round(grand_total, 2)


def save_results(rows: list, grand_total: float) -> None:
    """Ask user whether to save results and write CSV + TXT."""
    choice = input("\nSave results? (csv / txt / both / no): ").strip().lower()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if choice in ("csv", "both"):
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["Symbol", "Quantity", "Price_USD", "Total_USD"])
            writer.writeheader()
            writer.writerows(rows)
            writer.writerow({"Symbol": "TOTAL", "Quantity": "", "Price_USD": "", "Total_USD": grand_total})
        print(f"  ✅  CSV saved → {os.path.abspath(filename)}")

    if choice in ("txt", "both"):
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, "w") as f:
            f.write("Apexcify Technologys — Stock Portfolio Report\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*50 + "\n")
            f.write(f"{'Symbol':<8} {'Qty':>5}  {'Price':>10}  {'Total':>12}\n")
            f.write("-"*50 + "\n")
            for r in rows:
                f.write(f"{r['Symbol']:<8} {r['Quantity']:>5}  ${r['Price_USD']:>9.2f}  ${r['Total_USD']:>11.2f}\n")
            f.write("-"*50 + "\n")
            f.write(f"{'GRAND TOTAL':>40}  ${grand_total:>11.2f}\n")
        print(f"  ✅  TXT saved → {os.path.abspath(filename)}")


if __name__ == "__main__":
    display_available_stocks()
    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\n⚠  No stocks entered. Exiting.")
    else:
        rows = calculate_portfolio(portfolio)
        grand_total = display_portfolio_summary(rows)
        save_results(rows, grand_total)

    print("\nThank you for using Apexcify Technologys Stock Tracker!\n")
