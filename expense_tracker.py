expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    expenses.append((name, amount))
    print("Expense added successfully!\n")

def view_expenses():
    if not expenses:
        print("No expenses found.\n")
        return
    
    print("\nYour Expenses:")
    for item in expenses:
        print(item[0], "-", item[1])
    print()

def total_expense():
    total = 0
    for item in expenses:
        total += item[1]
    print("Total Expense:", total, "\n")

while True:
    print("1.Add Expense")
    print("2.View Expenses")
    print("3.Total Expense")
    print("4.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        break
    else:
        print("Invalid choice\n")