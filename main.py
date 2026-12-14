
# PERSONAL FINANCE APP v4.1

transactions = []


def get_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount < 0:
                print("Please enter a positive amount.")
            else:
                return amount
        except ValueError:
            print("Invalid input. Enter a number.")


def budget_calculator():
    print("\n--- MONTHLY BUDGET ---")
    income = get_amount("Monthly income (£): ")
    expenses = get_amount("Monthly expenses (£): ")
    savings = get_amount("Monthly savings (£): ")

    remaining = income - expenses - savings

    print(f"\nIncome: £{income:.2f}")
    print(f"Expenses: £{expenses:.2f}")
    print(f"Savings: £{savings:.2f}")
    print(f"Remaining: £{remaining:.2f}")

    if remaining > 0:
        print("Status: Money remaining.")
    elif remaining == 0:
        print("Status: Budget balanced.")
    else:
        print("Status: Spending exceeds income.")


def savings_calculator():
    print("\n--- SAVINGS GOAL ---")
    goal = get_amount("Savings goal (£): ")
    monthly = get_amount("Monthly amount saved (£): ")

    if monthly == 0:
        print("You need to save something first.")
    else:
        print(f"Time needed: {goal / monthly:.1f} months.")


def financial_tips():
    print("\n--- FINANCIAL TIPS ---")
    print("1. Track your spending.")
    print("2. Set realistic savings goals.")
    print("3. Separate needs from wants.")
    print("4. Review your budget regularly.")


def add_transaction():
    print("\n--- ADD TRANSACTION ---")
    description = input("Description: ")

    print("1. Income")
    print("2. Expense")
    choice = input("Choose transaction type: ")

    if choice == "1":
        amount = get_amount("Income amount (£): ")
        transaction_type = "Income"
    elif choice == "2":
        amount = get_amount("Expense amount (£): ")
        transaction_type = "Expense"
    else:
        print("Invalid transaction type.")
        return

    transactions.append({
        "description": description,
        "amount": amount,
        "type": transaction_type
    })

    print("Transaction added successfully!")


def view_transactions():
    print("\n--- TRANSACTION HISTORY ---")

    if not transactions:
        print("No transactions recorded yet.")
        return

    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        amount = transaction["amount"]

        if transaction["type"] == "Income":
            total_income += amount
            sign = "+"
        else:
            total_expenses += amount
            sign = "-"

        print(f'{transaction["description"]}: {sign}£{amount:.2f}')

    print("\n--- TOTALS ---")
    print(f"Income: £{total_income:.2f}")
    print(f"Expenses: £{total_expenses:.2f}")
    print(f"Balance: £{total_income - total_expenses:.2f}")


while True:
    print("\n==============================")
    print("     PERSONAL FINANCE APP")
    print("==============================")
    print("1. Monthly budget")
    print("2. Savings goal")
    print("3. Financial tips")
    print("4. Add transaction")
    print("5. View transactions")
    print("6. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        budget_calculator()
    elif choice == "2":
        savings_calculator()
    elif choice == "3":
        financial_tips()
    elif choice == "4":
        add_transaction()
    elif choice == "5":
        view_transactions()
    elif choice == "6":
        print("Thank you for using the app!")
        break
    else:
        print("Invalid option. Choose 1-6.")
