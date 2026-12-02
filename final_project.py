# Final Project: Expense Tracker
# This program allows users to add and track their expenses.

# This function loads saved expenses from the text file.
def load_expenses():
    expenses = []

    try:
        file = open("expenses.txt", "r")

        for line in file:
            parts = line.strip().split(",")

            if len(parts) == 3:
                expense = {
                    "item": parts[0],
                    "category": parts[1],
                    "amount": float(parts[2])
                }

                expenses.append(expense)

        file.close()

    except FileNotFoundError:
        print("No saved expenses found. Starting a new list.")

    return expenses
# This function asks the user for information and adds an expense.
def add_expense(expenses):
    item = input("Enter expense name: ")
    category = input("Enter expense category: ")

    amount = float(input("Enter expense amount: "))

    if amount <= 0:
        print("Invalid amount. Please enter an amount greater than zero.")

    else:
        expense = {
            "item": item,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    return expenses
# This function displays all expenses stored in the list.
def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses to display.")

    else:
        print("\n--- All Expenses ---")

        for expense in expenses:
            print("Item:", expense["item"])
            print("Category:", expense["category"])
            print("Amount: $", format(expense["amount"], ".2f"))
            print("--------------------")

    return len(expenses)
# This function calculates the total and average amount spent.
def calculate_total_and_average(expenses):
    total=0.0
    
    for expense in expenses:
        total = total + expense["amount"]
        
    if len(expenses) > 0:
        average = total / len(expenses)
    
    else:
        average = 0.0

    return total, average
# This funtion finds and displays all unique expense categories.
def show_categories(expenses):
    categories = set()
    
    for expense in expenses:
        categories.add(expense["category"])
   
    print("\n--- Unique categories ---")
   
    if len(categories) == 0:
        print("No categories found or entered.")
    
    else:
        for category in categories:
            print(category)
    
    return categories
# This funtions saves all expenses into the text file.
def save_expenses(expenses):
    file = open("expenses.txt", "w")

    for expense in expenses:
        file.write(expense["item"] + "," + expense["category"] + "," + str(expense["amount"]) + "\n")
    file.close()

    print("expenses saved successfully")

    return len(expenses)
# This function runs the main menu and controls the program.
def main():
    expenses = load_expenses()

    # A tuple sotroes the five menu options.
    menu_options = (
        "1. Add an expense",
        "2. View all expenses",
        "3. Show total and average",
        "4. Show unique categories",
        "5. Save and exit",
    )
    choice = ""
# This loop keeps the menu running until the user exits.
    while choice != "5":
        print("\n===== EXPENSE TRACKER =====")

        for option in menu_options:
            print(option)

        choice = input("Enter your choice (1-5): ")

        if choice == "1":

            try:
                 expenses = add_expense(expenses)

            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":

            total, average = calculate_total_average(expenses)

            print("\nTotal spent: $", format(total, ".2f"))
            print("Average expense: $", format(average, ".2f"))

        elif choice == "4":
            show_categories(expenses)

        elif choice == "5":
            save_expenses(expenses)

            print("Thank you for using My Expense Tracker.")

        else:
            print("Invalid choice. please enter a number from 1-5.")


# this starts the expense tracker program.
main()