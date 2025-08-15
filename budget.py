import matplotlib.pyplot as plt

def display_menu():
    print("\n=== Monthly Budget Manager ===")
    print("1. Enter Monthly Income")
    print("2. Add Expense Category")
    print("3. Set Savings Goal")
    print("4. View Budget Summary")
    print("5. View Expense Chart")
    print("6. Exit")
    return input("Select an option (1-6): ")

def main():
    income = 0
    expenses = {}
    saving_goal = 0
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            # Option 1: Enter Income
            if expenses:
                print("\nWarning: Changing income will clear all existing expenses.")
                confirm = input("Continue? (y/n): ").lower()
                if confirm == 'y':
                    income = float(input("Enter your monthly income: GH₵"))
                    expenses = {}
                    print(f"Income set to: GH₵{income:.2f}")
                else:
                    print("Income not changed.")
            else:
                income = float(input("Enter your monthly income: GH₵"))
                print(f"Income set to: GH₵{income:.2f}")
        
        elif choice == "2":
            # Option 2: Add Expenses
            if income == 0:
                print("\nPlease enter your income first (Option 1).")
                continue
                
            category = input("Enter expense category (or 'back'): ")
            if category.lower() == 'back':
                continue
                
            amount = float(input(f"Enter amount for {category}: GH₵"))
            print(f"Added {category}:GH₵{amount:.2f}")

        elif choice == "3":
            # Option 3: Set Savings Goal
            if income ==0:
                print("\nPlease enter your income first (option 1).")
                continue
            saving_goal = float(input("Enter your savings goal: GH₵"))
            print(f"Savings goal set to: GH₵{saving_goal:.2f}")    
        
        elif choice == "4":
            # Option 4: Budget Summary
            if income == 0:
                print("\nPlease enter your income first (Option 1).")
                continue
                
            if not expenses:
                print("\nNo expenses entered yet.")
                continue
                
            total_expenses = sum(expenses.values())
            remaining = income - total_expenses
            
            print("\n=== Budget Summary ===")
            print(f"Monthly Income: GH₵{income:.2f}")
            print(f"Total Expenses: GH₵{total_expenses:.2f}")
            print(f"Remaining Balance: GH₵{remaining:.2f}")
            
            if saving_goal > 0:
                print(f"\nSavings Goal: GH₵{saving_goal:.2f}")
                if remaining >= saving_goal:
                    print(" Savings goal achieved!")
                else:
                    print(f" Need GH₵{saving_goal - remaining:.2f} more to reach goal")
            
            print("\nExpense Breakdown:")
            for category, amount in expenses.items():
                percent = (amount / income) * 100
                print(f"- {category}: GH₵{amount:.2f} ({percent:.1f}%)")


        elif choice == "5":
             # Option 5: Expense Chart
             if not expenses:
                 print("\nNo expenses to display.")
                 continue
                
             plt.figure(figsize=(10, 6))
             plt.pie(expenses.values(), 
                    labels=expenses.keys(), 
                    autopct='%1.1f%%',
                    startangle=90)
             plt.title('Monthly Expense Distribution')
             plt.show()
        
        elif choice == "6":
            # Option 6: Exit
            print("\nExiting Budget Manager. Goodbye!")
            break
            
        else:
            print("\nInvalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()
