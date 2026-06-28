# Fixed stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}

print("=" * 45)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 45)

while True:
    print("\nAvailable Stocks:")
    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")

    stock_name = input("\nEnter Stock Symbol (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Invalid Stock Symbol!")
        continue

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            continue

        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity

    except ValueError:
        print("Please enter a valid number.")

print("\n" + "=" * 45)
print("          PORTFOLIO SUMMARY")
print("=" * 45)

total_value = 0

# Save results
file = open("portfolio.txt", "w")

file.write("STOCK PORTFOLIO SUMMARY\n")
file.write("-" * 40 + "\n")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    value = quantity * price

    total_value += value

    print(f"{stock:6} Quantity: {quantity:<4} Price: ${price:<4} Value: ${value}")

    file.write(
        f"{stock}  Quantity: {quantity}  Price: ${price}  Value: ${value}\n"
    )

print("-" * 45)
print(f"Total Portfolio Value = ${total_value}")

file.write("-" * 40 + "\n")
file.write(f"Total Portfolio Value = ${total_value}")

file.close()

print("\nPortfolio saved successfully to portfolio.txt")