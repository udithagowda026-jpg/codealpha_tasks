# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 300
}

total_investment = 0

print("📈 Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or type 'done' to finish): ").upper()
    
    if stock == "DONE":
        break
    
    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock] * quantity
        total_investment += investment
        print(f"Added {stock} worth ${investment}")
    else:
        print("Stock not found in list.")

print("\n💰 Total Investment Value: $", total_investment)

# Save result to file
with open("portfolio.txt", "w") as file:
    file.write("Total Investment Value: $" + str(total_investment))

print("📁 Result saved in portfolio.txt")
