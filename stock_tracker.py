stock_prices = {
    "AAPL": 180,
    "GOOGL": 140,
    "MSFT": 400,
    "TSLA": 250,
    "AMZN": 170
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

num_stocks = int(input("Enter the number of stocks you own: "))

for i in range(num_stocks):
    stock_name = input("\nEnter stock symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print(f"Investment in {stock_name}: ${investment}")
    else:
        print("Stock not available in database.")

print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment Value: $", total_investment)