
expenses = []

def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter category: ")
    note = input("Enter description: ")

    expense = {
        "amount": amount,
        "category": category,
        "note": note
    }

    expenses.append(expense)
    print("Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    total = 0

    for expense in expenses:
        print(expense)
        total += expense["amount"]

    print("Total Expenses:", total)

while True:
    print("\nPERSONAL EXPENSE TRACKER")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
