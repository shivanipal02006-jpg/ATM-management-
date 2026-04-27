import storage
def show_statement():
    print("Transactions: ")
    for t in storage.transactions:
        print(t)
