
# CodeAlpha Task 2: Stock Portfolio Tracker

# Predefined stock prices (sample values)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 175,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

while True:
    stock_name = input("\nEnter stock name: ").upper()

    if stock_name not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    investment = stock_prices[stock_name] * quantity

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    total_investment += investment

    print("Investment added successfully!")
    print("Stock:", stock_name)
    print("Investment value: $", investment)

    choice = input("\nAdd another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n========== PORTFOLIO SUMMARY ==========")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(stock, "| Quantity:", quantity, "| Value: $", value)

print("---------------------------------------")
print("Total Investment: $", total_investment)

# Save portfolio details to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock} - Quantity: {quantity}, Value: ${value}\n")

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully!")
print("Thank you for using Stock Portfolio Tracker!")
