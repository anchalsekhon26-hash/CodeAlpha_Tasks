import csv
prices = {
    "AAPL":180,
    "TSLA":250,
    "GOOGL":165,
    "MSFT":300,
    "AMZN":250,
    "META":500,
    "NFLX":600,
    "AMD":150,
    "ORCL":140
}
portfolio = {}
total = 0
print("WELCOME to Stock Portfolio Tracker")
print("Available stocks:", list(prices.keys()))
print("Type 'DONE' when you finish adding stocks.\n")
while True:
    name = input("Enter stock name:").upper().strip()
    if name == "DONE":
        break
    if name not in prices:
        print("Sorry, this stock is not in our list. Try Again.")
        continue
    try:
        quantity = int(input("Enter Quantity:"))
        if quantity <= 0:
            print("Quantity should be greater than 0.")
            continue
    except ValueError:
        print("Please enter a valid number.")
        continue
    if name in portfolio:
        portfolio[name] = portfolio[name] + quantity
    else:
        portfolio[name] = quantity
    print(name, "Added!\n")
if len(portfolio) == 0:
    print("No stocks added. Exiting Program.")
else:
    print("\n----PORTFOLIO SUMMARY----")
    rows = []
    for name, quantity in portfolio.items():
        price = prices[name]
        value = price*quantity
        total = total + value
        print(f"{name}: {quantity}*{price} = {value}")
        rows.append([name, quantity, price, value])
    print("Total Investment:",total)
    save = input("\nDo you want to save this summary? (yes/no):").lower().strip()
    if save == "yes":
        print("1. Save as TXT file")
        print("2. Save as CSV file")
        print("3. Save as both TXT & CSV ")
        choice = input("Enter your choice (1/2/3):").strip()
        if choice == "1" or choice == "3":
            with open("portfolio_summary.txt", "w") as txt_file:
                txt_file.write("---PORTFOLIO SUMMAR---\n")
                for row in rows:
                    txt_file.write(f"{row[0]}: {row[1]}*{row[2]} = {row[3]}\n")
                txt_file.write(f"\nTotal Investment: {total}\n")
            print("Saved to portfolio_summary.txt")
        if choice == "2" or choice == "3":
            with open("portfolio_summary.csv", "w", newline= "") as csv_file:
                writer = csv.writer(csv_file)
                writer.writerow(["Stock", "Quantity", "Price", "Value"])
                writer.writerows(rows)
                writer.writerow([" ", " ", "Total Investment", total])
            print("Saved to portfolio_summary.csv")
        if choice not in ["1", "2", "3"]:
            print("Invalid choice. File not saved.")