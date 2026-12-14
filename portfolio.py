import csv


def load_companies(filename):
    """Read the S&P file -> {ticker: company name}"""
    companies = {}
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            companies[row["Symbol"]] = row["Security"]
    return companies


def load_prices(filename):
    """Read prices.csv -> {ticker: current price}"""
    prices = {}
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            prices[row["Symbol"]] = float(row["Price"])
    return prices


def get_holdings(companies, prices):
    """Ask the user for stocks until they type 'done'."""
    portfolio = {}
    while True:
        ticker = input("Enter ticker (or 'done' to finish): ").strip().upper()
        if ticker == "DONE":
            break
        if ticker not in companies:
            print("That ticker is not in the S&P 500 list. Try again.")
            continue
        if ticker not in prices:
            print("No current price available for that ticker. Try another.")
            continue
        try:
            buy_price = float(input("  Buy price per share: "))
            shares = int(input("  Number of shares: "))
        except ValueError:
            print("  Please enter numbers only. Start this stock again.")
            continue
        if buy_price <= 0 or shares <= 0:
            print("  Values must be greater than zero. Start this stock again.")
            continue
        portfolio[ticker] = {"buy_price": buy_price, "shares": shares}
    return portfolio


def calculate(portfolio, companies, prices):
    """Work out the numbers for each holding. Returns a list of rows."""
    rows = []
    for ticker, info in portfolio.items():
        invested = info["buy_price"] * info["shares"]
        current_price = prices[ticker]
        value = current_price * info["shares"]
        gain = value - invested
        percent = gain / invested * 100
        rows.append({
            "ticker": ticker,
            "company": companies[ticker],
            "shares": info["shares"],
            "buy_price": info["buy_price"],
            "current_price": current_price,
            "invested": invested,
            "value": value,
            "gain": gain,
            "percent": percent,
        })
    return rows


def print_report(rows, total_invested, total_value):
    total_gain = total_value - total_invested
    total_percent = total_gain / total_invested * 100

    print()
    print("=" * 78)
    print("PORTFOLIO SUMMARY")
    print("=" * 78)
    print(f"{'Ticker':<8}{'Shares':>8}{'Buy':>10}{'Now':>10}{'Value':>14}{'Gain/Loss':>14}{'%':>10}")
    print("-" * 78)
    for r in rows:
        print(f"{r['ticker']:<8}{r['shares']:>8}{r['buy_price']:>10,.2f}"
              f"{r['current_price']:>10,.2f}{r['value']:>14,.2f}"
              f"{r['gain']:>+14,.2f}{r['percent']:>+9.2f}%")
    print("-" * 78)
    print(f"Total invested: {total_invested:,.2f}")
    print(f"Total value:    {total_value:,.2f}")
    print(f"Total gain/loss: {total_gain:+,.2f} ({total_percent:+.2f}%)")
    print("=" * 78)


def save_summary(rows, total_invested, total_value, filename):
    total_gain = total_value - total_invested
    total_percent = total_gain / total_invested * 100
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Ticker", "Company", "Shares", "Buy Price",
                         "Current Price", "Invested", "Current Value",
                         "Gain/Loss", "Gain/Loss %"])
        for r in rows:
            writer.writerow([r["ticker"], r["company"], r["shares"],
                             f"{r['buy_price']:.2f}", f"{r['current_price']:.2f}",
                             f"{r['invested']:.2f}", f"{r['value']:.2f}",
                             f"{r['gain']:.2f}", f"{r['percent']:.2f}"])
        writer.writerow(["TOTAL", "", "", "", "",
                         f"{total_invested:.2f}", f"{total_value:.2f}",
                         f"{total_gain:.2f}", f"{total_percent:.2f}"])
    print(f"Saved to {filename}")


def main():
    companies = load_companies("CSV.txt")
    prices = load_prices("prices.csv")

    print("Stock Portfolio Performance Tracker")
    print("Tickers with prices:", ", ".join(prices))
    portfolio = get_holdings(companies, prices)

    if not portfolio:
        print("No stocks entered. Goodbye!")
        return

    rows = calculate(portfolio, companies, prices)
    total_invested = sum(r["invested"] for r in rows)
    total_value = sum(r["value"] for r in rows)

    print_report(rows, total_invested, total_value)
    save_summary(rows, total_invested, total_value, "portfolio_summary.csv")


main()