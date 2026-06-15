import json
import csv
import requests
from datetime import date

FILE_NAME = "expenses.json"


# Load Expenses

def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("No expense file found. Creating new one...")
        return []

    except json.JSONDecodeError:
        print("Error: JSON file is corrupted.")
        return []


# ---------------------------
# Save Expenses
# ---------------------------
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# ---------------------------
# Add Expense
# ---------------------------
def add_expense(amount, category, desc):
    try:
        amount = float(amount)

        expenses = load_expenses()

        expense = {
            "id": len(expenses) + 1,
            "amount": amount,
            "category": category,
            "description": desc,
            "date": str(date.today())
        }

        expenses.append(expense)
        save_expenses(expenses)

        print(f"Expense #{expense['id']} saved")

    except ValueError:
        print("Invalid amount. Please enter a number.")

    except Exception as e:
        print("Error:", e)


# ---------------------------
# View Expenses
# ---------------------------
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    try:
        for exp in expenses:
            print(
                f"ID: {exp['id']} | "
                f"Amount: {exp['amount']} | "
                f"Category: {exp['category']} | "
                f"Description: {exp['description']} | "
                f"Date: {exp['date']}"
            )

    except KeyError as e:
        print(f"Missing field in expense record: {e}")


# ---------------------------
# Total By Category
# ---------------------------
def total_by_category():
    expenses = load_expenses()

    totals = {}

    try:
        for exp in expenses:
            category = exp["category"]
            amount = exp["amount"]

            totals[category] = totals.get(category, 0) + amount

        print(totals)
        return totals

    except KeyError as e:
        print(f"Missing field: {e}")
        return {}


# ---------------------------
# Bonus API Function
# ---------------------------
def get_usd_to_pkr():
    try:
        url = "https://open.er-api.com/v6/latest/USD"
        response = requests.get(url, timeout=5)

        data = response.json()

        return data["rates"]["PKR"]

    except Exception:
        print("Could not fetch exchange rate.")
        return None


# ---------------------------
# Monthly Summary
# ---------------------------
def monthly_summary():
    expenses = load_expenses()

    total = 0

    try:
        for exp in expenses:
            total += exp["amount"]

        print(f"\nTotal Spent: {total:.2f}")

        rate = get_usd_to_pkr()

        if rate:
            print(f"PKR Equivalent: {total * rate:.2f}")

    except KeyError as e:
        print(f"Missing field: {e}")


# ---------------------------
# Export CSV
# ---------------------------
def export_csv():
    expenses = load_expenses()

    try:
        with open("report.csv", "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(
                ["ID", "Amount", "Category", "Description", "Date"]
            )

            for exp in expenses:
                writer.writerow([
                    exp["id"],
                    exp["amount"],
                    exp["category"],
                    exp["description"],
                    exp["date"]
                ])

        print("CSV report exported successfully.")

    except KeyError as e:
        print(f"Missing field: {e}")

    except Exception as e:
        print("Error exporting CSV:", e)


# ---------------------------
# Menu
# ---------------------------
def main():
    while True:
        print("\n===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total By Category")
        print("4. Monthly Summary")
        print("5. Export CSV")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = input("Amount: ")
            category = input("Category: ")
            desc = input("Description: ")

            add_expense(amount, category, desc)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_by_category()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            export_csv()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
