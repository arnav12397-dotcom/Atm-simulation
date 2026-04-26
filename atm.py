def check_balance(balance):
    print(f"Your current balance is ₹{balance}")


def withdraw_money(balance,transactions):
    withdraw_amount = str(input("Enter the amount to withdraw: "))
    if not withdraw_amount.isdigit() :
        print("Invalid input. Please enter a numeric value.")
        return balance
    withdraw_amount = float(withdraw_amount)
    if withdraw_amount <= 0:
        print("Invalid amount. Please enter a positive number.")
    elif withdraw_amount > balance:
        print("Insufficient funds. Please try again.")
    else:
        balance -= withdraw_amount
        transactions.append ({"Type": "Withdrawal"
                              , "Amount": withdraw_amount,
                                "Balance": balance})
        print(f"You have withdrawn ₹{withdraw_amount}. Your new balance is ₹{balance}.")
    return balance



def deposit_money(balance, transactions):
    deposit_amount = str(input("Enter the amount to deposit: "))
    if not deposit_amount.isdigit() :
        print("Invalid input. Please enter a numeric value.")
        return balance
    deposit_amount = float(deposit_amount)
    if deposit_amount <= 0:
        print("Invalid amount. Please enter a positive number.")
    else:
        balance += deposit_amount
        transactions.append ({"Type": "Deposit",
                               "Amount": deposit_amount,
                                 "Balance": balance})
        print(f"You have deposited ₹{deposit_amount}. Your new balance is ₹{balance}.")
    return balance