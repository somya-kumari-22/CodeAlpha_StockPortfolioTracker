import csv
import os

# TASK 2: Stock Portfolio Tracker — CodeAlpha

STOCK_PRICES = {
    "AAPL":  180,
    "TSLA":  250,
    "GOOGL": 140,
    "AMZN":  178,
    "MSFT":  415,
    "INFY":   18,
    "TCS":    38,
    "RELIANCE": 30,
    "WIPRO":  5,
    "NFLX":  620,
}

def show_available_stocks():
    print("\n📈 Available Stocks:")
    print("-" * 35)
    print(f"  {'Symbol':<12} {'Price (USD)':>10}")
    print("-" * 35)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<12} ${price:>9}")
    print("-" * 35)

def get_portfolio():
    portfolio = {}
    print("\n💼 Enter your stock holdings.")
    print("   (Type 'done' when finished)\n")

    while True:
        symbol = input("   Stock symbol (e.g. AAPL): ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print(f"   ⚠️  '{symbol}' not found. Please choose from the list above.\n")
            continue
        try:
            qty = int(input(f"   Quantity of {symbol}: ").strip())
            if qty <= 0:
                print("   ⚠️  Quantity must be a positive number.\n")
                continue
            if symbol in portfolio:
                portfolio[symbol] += qty
            else:
                portfolio[symbol] = qty
            print(f"   ✅ Added {qty} x {symbol}\n")
        except ValueError:
            print("   ⚠️  Please enter a valid number.\n")

    return portfolio

def calculate_portfolio(portfolio):
    results = []
    total = 0
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * qty
        total += value
        results.append((symbol, qty, price, value))
    return results, total

def display_portfolio(results, total):
    print("\n" + "=" * 55)
    print("         📊  YOUR STOCK PORTFOLIO SUMMARY")
    print("=" * 55)
    print(f"  {'Stock':<10} {'Qty':>6} {'Price':>10} {'Value':>12}")
    print("-" * 55)
    for symbol, qty, price, value in results:
        print(f"  {symbol:<10} {qty:>6} ${price:>9} ${value:>11,}")
    print("-" * 55)
    print(f"  {'TOTAL INVESTMENT':.<38} ${total:>11,}")
    print("=" * 55)

def save_to_file(results, total):
    print("\n💾 Save your portfolio?")
    print("   1. Save as .txt")
    print("   2. Save as .csv")
    print("   3. Don't save")
    choice = input("   Choose (1/2/3): ").strip()

    if choice == "1":
        filename = "portfolio.txt"
        with open(filename, "w") as f:
            f.write("STOCK PORTFOLIO SUMMARY\n")
            f.write("=" * 50 + "\n")
            f.write(f"{'Stock':<10} {'Qty':>6} {'Price':>10} {'Value':>12}\n")
            f.write("-" * 50 + "\n")
            for symbol, qty, price, value in results:
                f.write(f"{symbol:<10} {qty:>6} ${price:>9} ${value:>11,}\n")
            f.write("-" * 50 + "\n")
            f.write(f"{'TOTAL':<10} {' ':>6} {' ':>10} ${total:>11,}\n")
        print(f"   ✅ Saved as '{filename}'")

    elif choice == "2":
        filename = "portfolio.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price (USD)", "Value (USD)"])
            for symbol, qty, price, value in results:
                writer.writerow([symbol, qty, price, value])
            writer.writerow(["TOTAL", "", "", total])
        print(f"   ✅ Saved as '{filename}'")

    else:
        print("   ℹ️  Portfolio not saved.")

def main():
    print("\n" + "=" * 55)
    print("    💹  STOCK PORTFOLIO TRACKER — CodeAlpha  💹")
    print("=" * 55)

    show_available_stocks()

    portfolio = get_portfolio()

    if not portfolio:
        print("\n⚠️  No stocks entered. Exiting.\n")
        return

    results, total = calculate_portfolio(portfolio)
    display_portfolio(results, total)
    save_to_file(results, total)

    print("\n👋 Thank you for using Stock Portfolio Tracker!\n")

if __name__ == "__main__":
    main()