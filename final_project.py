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