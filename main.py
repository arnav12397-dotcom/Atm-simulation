from atm import check_balance, withdraw_money, deposit_money
from transiction import transaction_history 
def choosing_function():
    balance = 0
    transactions = []
    while True:
        print("Please choose an option:")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")
        if not choice.isdigit() or int(choice) not in range(1, 6):
            print("Invalid choice. Please enter a number between 1 and 5.")
            continue

        if choice == '1':
            check_balance(balance)
           
            
        elif choice == '2':
            balance = withdraw_money(balance, transactions)
            
        elif choice == '3':
            balance = deposit_money(balance, transactions)
            
        elif choice == '4':
            transactions = transaction_history(transactions)
        elif choice == '5':
            print("Thank you for using the ATM Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
menu = """
***************************
Welcome to ATM Management System
***************************
"""
print(menu)
choosing_function()
