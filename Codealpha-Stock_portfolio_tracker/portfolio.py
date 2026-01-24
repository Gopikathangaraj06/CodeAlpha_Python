portfolio = {}

while True:
    print("\n📊 Stock Portfolio Tracker")
    print("1. Add stock")
    print("2. View portfolio")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        symbol = input("Enter stock symbol: ").upper()
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per stock: "))

        portfolio[symbol] = {
            "quantity": quantity,
            "price": price
        }

        print("✅ Stock added successfully!")

    elif choice == "2":
        if not portfolio:
            print("⚠️ Portfolio is empty.")
        else:
            total_value = 0
            print("\nYour Portfolio:")

            for stock, details in portfolio.items():
                value = details["quantity"] * details["price"]
                total_value += value
                print(f"{stock} → Qty: {details['quantity']}, Price: {details['price']}, Value: {value}")

            print("💰 Total Portfolio Value:", total_value)

    elif choice == "3":
        print("👋 Exiting Portfolio Tracker. Goodbye!")
        break

    else:
        print("❌ Invalid choice. Try again.")
