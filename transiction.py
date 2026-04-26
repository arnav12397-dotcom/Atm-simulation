def transaction_history(transactions):
    if not transactions:
        print("No transactions found.")
    else:
        print("Transaction History:")
        for transaction in transactions:
            print(f"{transaction['Type']}: ₹{transaction['Amount']} (Balance: ₹{transaction['Balance']})")