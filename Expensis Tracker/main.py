import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("app.json")


def load_data():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as data_file:
            contents = data_file.read()
    except FileNotFoundError:
        return {"total_income": None, "expenses": {}}

    if not contents.strip():
        return {"total_income": None, "expenses": {}}

    try:
        data = json.loads(contents)
    except json.JSONDecodeError as error:
        raise ValueError(f"Could not read data from {DATA_FILE}: {error}") from error

    if not isinstance(data, dict):
        raise ValueError(f"Data in {DATA_FILE} must be a JSON object.")

    total_income = data.get("total_income")
    expenses = data.get("expenses", {})
    if total_income is not None and (
        isinstance(total_income, bool) or not isinstance(total_income, (int, float))
    ):
        raise ValueError(f"total_income in {DATA_FILE} must be a number or null.")
    if not isinstance(expenses, dict) or any(
        not isinstance(name, str)
        or isinstance(amount, bool)
        or not isinstance(amount, (int, float))
        for name, amount in expenses.items()
    ):
        raise ValueError(f"expenses in {DATA_FILE} must map names to numbers.")

    return {"total_income": total_income, "expenses": expenses}


def save_data(total_income, expenses):
    data = {"total_income": total_income, "expenses": expenses}
    with DATA_FILE.open("w", encoding="utf-8") as data_file:
        json.dump(data, data_file, indent=4)
        data_file.write("\n")


def main():
    data = load_data()
    total_income = data["total_income"]
    expenses = data["expenses"]

    if total_income is None:
        total_income = float(input("Enter your total income: "))

    print("Welcome to expenses tracker!")

    try:
        while True:
            print(
                """Select your option
    1. Add Expense
    2. View Expense
    3. Delete Expense
    4. Summary
    5. Exit"""
            )
            option = input("Enter your option: ")

            if option == "1":
                print("Add Expense")
                name = input("Enter the name of expense: ")
                amount = float(input("Enter the amount of expense: "))
                expenses[name] = amount
                print("Expense added successfully!")
            elif option == "2":
                print("You are in view expenses")
                print(expenses.items())
            elif option == "3":
                print("You are in delete expense")
                name = input("Enter the name of expense to delete: ")
                if name in expenses:
                    del expenses[name]
                    print("Expense deleted successfully!")
                else:
                    print("Expense not found!")
            elif option == "4":
                print("You are in summary")
                total_expense = sum(expenses.values())
                print(f"Total Income: {total_income}")
                print(f"Total Expense: {total_expense}")
                print(f"Your total savings: {total_income - total_expense}")
            elif option == "5":
                print("You are exiting the program")
                break
            else:
                print("Invalid option. Please choose from 1 to 5.")
    finally:
        save_data(total_income, expenses)


if __name__ == "__main__":
    main()
