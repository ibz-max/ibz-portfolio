
# ==========================================
# PERSONAL FINANCE CALCULATOR
# VERSION 5.0
# ==========================================

transactions = []
savings_goals = []


def get_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))

            if amount < 0:
                print("Amount cannot be negative.")
            else:
                return amount

        except ValueError:
            print("Please enter a valid number.")


def show_balance():
    income = sum(t["amount"] for t in transactions if t["type"] == "Income")
    expenses = sum(t["amount"] for t in transactions if t["type"] == "Expense")

    balance = income - expenses

    print("\n========== ACCOUNT SUMMARY ==========")
    print(f"Total income:   £{income:.2f}")
    print(f"Total expenses: £{expenses:.2f}")
    print(f"Current balance: £{balance:.2f}")
    print("=====================================")


def budget_calculator():
    print("\n========== MONTHLY BUDGET ==========")

    income = get_amount("Monthly income (£): ")
    expenses = get_amount("Monthly expenses (£): ")
    savings = get_amount("Monthly savings (£): ")

    remaining = income - expenses - savings

    print("\n---------- BUDGET REPORT ----------")
    print(f"Income: £{income:.2f}")
    print(f"Expenses: £{expenses:.2f}")
    print(f"Savings: £{savings:.2f}")
    print(f"Money remaining: £{remaining:.2f}")

    if remaining < 0:
        print("Warning: Your budget is over your income!")
    elif remaining == 0:
        print("Your budget is fully allocated.")
    else:
        print("You have money left over.")


def add_transaction():
    print("\n========== ADD TRANSACTION ==========")

    description = input("Description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    amount = get_amount("Amount (£): ")

    if amount == 0:
        print("Transaction amount must be greater than zero.")
        return

    print("\n1. Income")
    print("2. Expense")

    transaction_type = input("Choose type: ").strip()

    if transaction_type == "1":
        transaction_type = "Income"
    elif transaction_type == "2":
        transaction_type = "Expense"
    else:
        print("Invalid transaction type.")
        return

    categories = [
        "Food",
        "Transport",
        "Shopping",
        "Bills",
        "Entertainment",
        "Education",
        "Other"
    ]

    print("\nChoose a category:")

    for number, category in enumerate(categories, start=1):
        print(f"{number}. {category}")

    try:
        category_choice = int(input("Category: "))

        if category_choice < 1 or category_choice > len(categories):
            print("Invalid category.")
            return

    except ValueError:
        print("Please enter a valid category number.")
        return

    category = categories[category_choice - 1]

    transaction = {
        "description": description,
        "amount": amount,
        "type": transaction_type,
        "category": category
    }

    transactions.append(transaction)

    print("\nTransaction added successfully!")


def view_transactions():
    print("\n========== TRANSACTION HISTORY ==========")

    if not transactions:
        print("No transactions recorded yet.")
        return

    for number, transaction in enumerate(transactions, start=1):
        print(f"\nTransaction {number}")
        print(f"Description: {transaction['description']}")
        print(f"Amount: £{transaction['amount']:.2f}")
        print(f"Type: {transaction['type']}")
        print(f"Category: {transaction['category']}")

    show_balance()


def spending_report():
    print("\n========== SPENDING REPORT ==========")

    category_totals = {}

    for transaction in transactions:
        if transaction["type"] == "Expense":
            category = transaction["category"]

            category_totals[category] = (
                category_totals.get(category, 0) + transaction["amount"]
            )

    if not category_totals:
        print("No expenses recorded yet.")
        return

    total = sum(category_totals.values())

    for category, amount in category_totals.items():
        percentage = (amount / total) * 100

        print(f"{category}: £{amount:.2f} ({percentage:.1f}%)")

    print("--------------------------------------")
    print(f"Total spending: £{total:.2f}")


def add_savings_goal():
    print("\n========== CREATE SAVINGS GOAL ==========")

    name = input("What are you saving for? ").strip()

    if not name:
        print("Goal name cannot be empty.")
        return

    target = get_amount("Savings target (£): ")

    if target == 0:
        print("Target must be greater than zero.")
        return

    saved = get_amount("Amount already saved (£): ")

    goal = {
        "name": name,
        "target": target,
        "saved": saved
    }

    savings_goals.append(goal)

    print("\nSavings goal created successfully!")


def view_savings_goals():
    print("\n========== SAVINGS GOALS ==========")

    if not savings_goals:
        print("No savings goals created yet.")
        return

    for number, goal in enumerate(savings_goals, start=1):
        percentage = min((goal["saved"] / goal["target"]) * 100, 100)
        remaining = max(goal["target"] - goal["saved"], 0)

        print(f"\nGoal {number}: {goal['name']}")
        print(f"Target: £{goal['target']:.2f}")
        print(f"Saved: £{goal['saved']:.2f}")
        print(f"Remaining: £{remaining:.2f}")
        print(f"Progress: {percentage:.1f}%")

        if goal["saved"] >= goal["target"]:
            print("Goal completed!")


def update_savings_goal():
    view_savings_goals()

    if not savings_goals:
        return

    try:
        choice = int(input("\nChoose goal number to update: "))

        if choice < 1 or choice > len(savings_goals):
            print("Invalid goal number.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    goal = savings_goals[choice - 1]

    amount = get_amount("How much have you added (£)? ")

    goal["saved"] += amount

    print(f"\nUpdated savings for {goal['name']}!")
    print(f"Total saved: £{goal['saved']:.2f}")


def financial_tips():
    tips = [
        "Track your spending regularly.",
        "Set realistic savings goals.",
        "Try to avoid unnecessary purchases.",
        "Plan your monthly budget.",
        "Build an emergency savings fund.",
        "Compare prices before buying something.",
        "Review your subscriptions regularly."
    ]

    print("\n========== FINANCIAL TIPS ==========")

    for number, tip in enumerate(tips, start=1):
        print(f"{number}. {tip}")


def main():
    while True:
        print("\n")
        print("======================================")
        print("       PERSONAL FINANCE CALCULATOR")
        print("              VERSION 5.0")
        print("======================================")

        print("1. Monthly budget calculator")
        print("2. Add transaction")
        print("3. View transaction history")
        print("4. View account balance")
        print("5. Spending report")
        print("6. Create savings goal")
        print("7. View savings goals")
        print("8. Update savings goal")
        print("9. Financial tips")
        print("10. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            budget_calculator()

        elif choice == "2":
            add_transaction()

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            show_balance()

        elif choice == "5":
            spending_report()

        elif choice == "6":
            add_savings_goal()

        elif choice == "7":
            view_savings_goals()

        elif choice == "8":
            update_savings_goal()

        elif choice == "9":
            financial_tips()

        elif choice == "10":
            print("\nThank you for using Personal Finance Calculator!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please choose 1-10.")


main()
