from datetime import date
import json
from tabulate import tabulate

class ExpenseTracker:
    def __init__(self):
        self.Expense_list = []
        self.count = 0
    
    def AddExpense(self):
        
        while True:
            try:
                Amount = float(input("Enter Amount ($) (Enter 0 to exit): "))
            except ValueError:
                print("Invalid Input. Enter a number")
                continue
            if Amount == 0:
                break
            Category = input("Enter the category of expense: ")
            Description = input("Enter details of the expense: ")
            Expense = {
                "ExpenseID" : f"Expense{self.count + 1}",
                "Amount" : f"${Amount}",
                "Category" : Category,
                "Description" : Description ,
                "Date" : date.today().isoformat()
            }
            self.count += 1
            self.Expense_list.append(Expense)
        with open("Expenses.txt", 'w') as f:
            json.dump(self.Expense_list, f, indent=4)
        return self.Expense_list
    
    def ViewExpense(self):
        with open("Expenses.txt", 'r') as f:
            self.Expense_list = json.load(f)
        return self.Expense_list
    
    def TotalSpending(self):
        total_spending = 0
        for expense in self.Expense_list:
            spending = expense["Amount"].replace("$", "")
            total_spending += int(spending)
        return total_spending

    def FilterByCategory(self):
        filtered_list = []
        found = False
        filter_category = input("Enter the category to filter: ")
        for expense in self.Expense_list:
            if expense["Category"].lower() == filter_category.strip().lower():
                found = True
                filtered_list.append(expense)
        if not found:
            print("Category not found!")
        return filtered_list
    def DeleteExpense(self):
        while True:
            found = False
            try:
                id_to_delete = int(input("Enter the expense ID number to delete: "))
            except ValueError:
                print("Enter a valid number")
                continue
            for expense in self.Expense_list:
                if f"Expense{id_to_delete}" == expense["ExpenseID"]:
                    found = True
                    self.Expense_list.remove(expense)
            if not found:
                print("ID not found")
            break
        with open("Expenses.txt", 'w') as f:
            json.dump(self.Expense_list, f, indent=4)
        return self.Expense_list

try:
    with open("Expenses.txt", 'r') as f:
        Expense_list = json.load(f)
        if Expense_list:        
            max_id = max(int(expense["ExpenseID"].replace("Expense", "")) for expense in Expense_list)
            count = max_id + 1
        else: 
            count = 0
except (FileNotFoundError, json.JSONDecodeError):
    Expense_list = []
    count = 0

Menu = [
    "1. Add Expense",
    "2. View Expenses",
    "3. Total Spending",
    "4. Filter by Category",
    "5. Delete Expense",
    "6. Exit"
]

tracker = ExpenseTracker()
tracker.Expense_list = Expense_list
tracker.count = count


while True:
    print(f"Menu:\n {Menu[0]}\n {Menu[1]}\n {Menu[2]}\n {Menu[3]}\n {Menu[4]}\n {Menu[5]}\n")
    try:
        Choice = int(input("Choose from menu and enter a number from 1 - 6: "))
    except ValueError:
        print("Invalid Input.")
        continue

    if Choice == 1:
        expense = tracker.AddExpense()
        print(tabulate(expense, headers = "keys", tablefmt = "grid"))

    elif Choice == 2:
        expense = tracker.ViewExpense()
        print(tabulate(expense, headers = "keys", tablefmt = "grid"))
    elif Choice == 3:
        expense = tracker.TotalSpending()
        print(f"Total Spendings: ${expense}")
    elif Choice == 4:
        expense = tracker.FilterByCategory()
        print(tabulate(expense, headers = "keys", tablefmt = "grid")) 
    elif Choice == 5:
        expense = tracker.DeleteExpense()
        print(tabulate(expense, headers = "keys", tablefmt = "grid")) 
    elif Choice == 6:
        print("Exiting... Thankyou!!")
        break
    else:
        print("Please choose a number between 1 - 6")