import storage
def withdraw_money():
    amount = int(input("Enter amount: "))
    if amount <= storage.balance:
        storage.balance -= amount
        storage.transactions.append("Withdraw" + str(amount))
    else:
        print("Not enough balance")
    
    