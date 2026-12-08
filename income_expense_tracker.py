
# Personal Income and Expense Tracker
# Student: Donald Idugboe
# GitHub: Kiddrose1
# IS 3020 Final Project
import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "transactions.csv"
def add_transaction(transactions):
    """Collect and store a new transaction."""
    transaction_type = input("Income or expense: ").lower()

    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type.")
        return

    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: $"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    transaction = {
        "date": date,
        "type": transaction_type,
        "category": category,
        "description": description,
        "amount": amount
    }

    transactions.append(transaction)
    print("Transaction added successfully!")

def view_transactions(transactions):
    """Display all recorded transactions."""
    if not transactions:
        print("No transactions recorded.")
        return

    print("\nTransaction History")

    for number, transaction in enumerate(transactions, start=1):
        print(f"{number}. {transaction['date']} | "
              f"{transaction['type']} | "
              f"{transaction['category']} | "
              f"{transaction['description']} | "
              f"${transaction['amount']:.2f}")


def calculate_summary(transactions):
    """Calculate income, expenses, and remaining balance."""
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        if transaction["type"] == "income":
            total_income += transaction["amount"]
        elif transaction["type"] == "expense":
            total_expenses += transaction["amount"]

    balance = total_income - total_expenses

    print("\nFinancial Summary")
    print(f"Total Income: ${total_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Balance: ${balance:.2f}")



def delete_transaction(transactions):
    """Remove a selected transaction."""
    if not transactions:
        print("No transactions to delete.")
        return

    view_transactions(transactions)

    try:
        number = int(input("Enter transaction number to delete: "))

        if 1 <= number <= len(transactions):
            transactions.pop(number - 1)
            print("Transaction deleted successfully!")
        else:
            print("Invalid transaction number.")

    except ValueError:
        print("Please enter a valid number.")



def save_transactions(transactions):
    """Save transactions to a CSV file."""
    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            fields = ["date", "type", "category", "description", "amount"]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(transactions)

        print("Transactions saved successfully.")

    except OSError as error:
        print(f"Error saving transactions: {error}")


def load_transactions():
    """Load previously saved transactions."""
    transactions = []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                transactions.append(row)

    except FileNotFoundError:
        pass

    except (OSError, ValueError, KeyError) as error:
        print(f"Error loading transactions: {error}")

    return transactions



def main_menu():
    transactions = load_transactions()

    while True:
        print("\nPersonal Income and Expense Tracker")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. View Financial Summary")
        print("4. Delete Transaction")
        print("5. Exit")

        choice = input("Enter your choice: ")


        if choice == "1":
            add_transaction(transactions)
            save_transactions(transactions)
        elif choice == "2":
            view_transactions(transactions)
        elif choice == "3":
            calculate_summary(transactions)
        elif choice == "4":
            delete_transaction(transactions)
            save_transactions(transactions)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")



if __name__ == "__main__":
    main_menu()