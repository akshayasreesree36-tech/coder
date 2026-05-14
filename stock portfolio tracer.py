# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "AMZN": 3400
}

portfolio = {}

# Taking user input
n = int(input("Enter number of different stocks: "))

for i in range(n):
    stock = input(f"Enter stock name {i+1}: ").upper()
    
    if stock not in stock_prices:
        print("Stock not found in price list. Skipping...")
        continue
    
    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = quantity

# Calculating total investment
total_investment = 0

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    total_value = price * quantity
    total_investment += total_value
    print(f"{stock}: {quantity} shares × ${price} = ${total_value}")

print("\nTotal Investment Value: $", total_investment)
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-----------------------\n")
    
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        total_value = price * quantity
        file.write(f"{stock}: {quantity} × ${price} = ${total_value}\n")
    
    file.write(f"\nTotal Investment: ${total_investment}")
    import csv

with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)
    
    writer.writerow(["Stock", "Quantity", "Price", "Total Value"])
    
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        total_value = price * quantity
        writer.writerow([stock, quantity, price, total_value])
    
    writer.writerow([])
    writer.writerow(["Total Investment", "", "", total_investment])
    