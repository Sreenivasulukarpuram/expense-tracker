
from datetime import date
from tabulate import tabulate

def add_new_expense(expenses: list[dict]) -> None:
    print("Add Expense below")

    amount_str = input("Enter amount (e.g., 120.50): ").strip()
    category = input("Enter category (e.g., Food/Travel/Rent): ").strip()
    description = input("Enter description (e.g., Uber Auto): ").strip()

    if not amount_str:
        print("Amount cannot be empty!!")
        return
    
    try:
        amount = float(amount_str)
    except ValueError:
        print("Amount cast to Float is failed!!")
        return

    if amount <= 0:
        print("Amount should be greater than zero (0)")
        return
    
    if not category:
        print("Category must be provided")

    expense = {
        "date" : str(date.today()),
        "amount" : amount,
        "category" : category,
        "description" : description
    }
    
    expenses.append(expense)
    print("Expense addition is successful")



def list_expenses(expenses: list[dict]) -> None :
    print("All Expenses================")
    if not expenses:
        print("No Expenses found!!")
        return

    rows = []
    for i in expenses:
        rows.append([i['date'], i['amount'], i['category'], i['description']])

    print(tabulate(rows, headers=["Date", "Amount", "Category", "Description"], tablefmt="grid"))


def show_total(expenses: list[dict]) -> None:
    print("\nTotal Expense!!!!")
    if not expenses:
        print("No Expenses found!!")
        return
    total = 0.0
    for e in expenses:
        total += float(e['amount'])

    print(f"Total expenses: {total:.2f}")


def show_category_summary(expenses: list[dict]):
    print("\nCategory Summary")
    if not expenses:
        print("No Expenses found!!")
        return
    summary = {}
    for e in expenses:
        cat = e['category']
        amt = float(e['amount'])
        summary[cat] = summary.get(cat, 0.0) + amt

    rows = []
    for cat, amt in summary.items():
        rows.append([cat, f"{amt:.2f}"])

    print(tabulate(rows, headers=["Category", "Total"], tablefmt="grid"))

             

