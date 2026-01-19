# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 320
}

portfolio = {}
total_value = 0

print("📈 Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available.")
        continue

    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = quantity

# Calculate total investment
print("\n📊 Portfolio Summary")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_value += value
    print(f"{stock} - Quantity: {qty}, Value: ₹{value}")

print("\n💰 Total Investment Value: ₹", total_value)

# Save to file
save = input("\nDo you want to save this to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            file.write(f"{stock} - Quantity: {qty}, Value: ₹{value}\n")
        file.write(f"\nTotal Investment Value: ₹{total_value}")

    print("📁 Portfolio saved to portfolio.txt")
