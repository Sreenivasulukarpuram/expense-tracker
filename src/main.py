from storage import load_expenses, save_expenses
from tracker import add_new_expense, list_expenses, show_category_summary, show_total

def show_manu() -> None:
    print("\n==============================")
    print(" Personal Expense Tracker")
    print("==============================")
    print("1) Add Expense")
    print("2) View All Expenses")
    print("3) Total Spending")
    print("4) Category Summary")
    print("5) Save & Exit")
    print("==============================")


def main() -> None:
    expenses = load_expenses()
    
    while True:
        choice = input("Choose your open (1 to 5): ").strip()
        if choice == "1":
            add_new_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            show_category_summary(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("Saved the expense!!")
            break
        else:
            print("Invalid selection. Please choose 1 - 5")


if __name__  == "__main__":
    main()

