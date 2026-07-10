# ==========================================
# CodeAlpha Internship Project
# Project Name: Stock Portfolio Tracker
# Developed by: Ashvini Khedkar
# ==========================================

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 330,
    "AMZN": 170
}

print("=" * 50)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 50)

total_investment = 0

while True:

    # Ask user to enter stock name
    stock = input("\nEnter Stock Name (AAPL/TSLA/GOOGL/MSFT/AMZN): ").upper()

    # Check whether stock exists
    if stock not in stock_prices:
        print("❌ Invalid Stock Name! Please try again.")
        continue

    # Ask quantity
    quantity = int(input("Enter Quantity: "))

    # Calculate investment
    investment = stock_prices[stock] * quantity

    # Add to total
    total_investment += investment

    print(f"Investment in {stock}: ${investment}")

    # Ask if user wants to continue
    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n" + "=" * 50)
print(f"Total Investment Value = ${total_investment}")
print("=" * 50)

# Save result to a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Tracker\n")
    file.write("========================\n")
    file.write(f"Total Investment Value = ${total_investment}")

print("\n✅ Portfolio saved successfully in 'portfolio.txt'")