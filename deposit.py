import storage
def deposit_money():
    amount = int(input("Enter amount: "))
    storage.balance += amount
    storage.transactions.append("Deposited" + str(amount))
    print("Deposit done")