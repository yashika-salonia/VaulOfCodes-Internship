from ExpenseTracker.expense import Expense
import datetime

def main():
    print(f"🎯 Running expense tracker!")
    expense_file_path="expenses.csv"
    budget=2500

    # Get user input for expense
    expense=get_user_expense()

    # Write the expense to a file
    save_user_expense_to_file(expense,expense_file_path)

    # Read file and summarize the expenses
    summarize_user_expense(expense_file_path,budget)

def get_user_expense():
    print("🎯 Getting user expense..")
    expense_name=input("please enter expense name: ")
    expense_amount = float(input("please enter expense amount: "))


    expense_category=[
        "🥗 Food",
        "🏡 Home",
        "🚌 Transport",
        "🎉 Fun",
        "✨ Misc",
    ]

    while True:
        print("Select the category of expense: ")
        for i, category_name in enumerate(expense_category):
            print(f" {i+1}. {category_name}")
        
        value_range=f"[1 - {len(expense_category)}]"
        selected_index = int(input(f"Enter a category no {value_range}: "))-1

        if selected_index in range(len(expense_category)):
            selected_category=expense_category[selected_index]

            # new_expense is the instance of Expense class
            new_expense = Expense(
                name=expense_name,
                category=selected_category,
                amount=expense_amount,
            )
            return new_expense
        else:
            print(f"Invalid input. Please try again!")

def save_user_expense_to_file(expense:Expense,expense_file_path):
    print(f"🎯 Saving User Expenses: {expense} to {expense_file_path}")
    with open(expense_file_path, "a", encoding="utf-8") as f:
        f.write(f"{expense.name},{expense.amount},{expense.category}\n")

def summarize_user_expense(expense_file_path, budget):
    print("🎯 Summarizing your expenses...")
    expenses: list[Expense]=[]
    with open(expense_file_path, "r",encoding="utf-8") as f:
        lines=f.readlines()
        for line in lines:
            expense_name, expense_amount,expense_category=line.strip().split(",")
            line_expense=Expense(
                name=expense_name,amount=float(expense_amount),category=expense_category,)
            expenses.append(line_expense)
    
    print(f"Total number of expenses: {len(expenses)}")

    amount_by_category={}
    for expense in expenses:
        key=expense.category
        if key in amount_by_category:
            amount_by_category[key]+=expense.amount
        else:
            amount_by_category[key]=expense.amount
    
    print("Expenses by category:")
    for key, amount in amount_by_category.items():
        print(f" {key}: ₹{amount:.2f}")

    total_expense = sum([x.amount for x in expenses])
    print(f"Total expenses: ₹{total_expense:.2f}")

    remaining_budget = budget - total_expense
    if remaining_budget >= 0:
        print(f"✅ Remaining budget: ₹{remaining_budget:.2f}")
    else:
        print(f"❌ Over budget by: ₹{-remaining_budget:.2f}")

if __name__=="__main__":
    main()