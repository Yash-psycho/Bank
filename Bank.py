def deposit(trans, bal):
    amount = float(input("Enter the deposit amount: "))
    bal += amount
    trans.append(f"Deposited: ${amount:.2f}")
    print(f"${amount:.2f} deposited successfully")
    return bal  
    

def withdraw(trans, bal):
    amount = float(input("Enter the withdraw amount: "))
    if amount > bal:
        print("Insufficient balance")
        return bal
    
    bal -= amount
    trans.append(f"Withdrawn: ${amount:.2f}")
    print(f"₹{amount:.2f} withdrawn successfully")
    return bal  


def history(trans):
    print("\nTransaction History:")
    if not trans:   
        print("No transactions yet.")
    else:
        for t in trans:
            print(t)


balance = 0
transactions = []

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Transaction History")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        balance = deposit(transactions, balance)  
        
    elif choice == 2:
        balance = withdraw(transactions, balance) 

    elif choice == 3:
        print(f"Current Balance: ₹{balance:.2f}")

    elif choice == 4:
        history(transactions)

    elif choice == 5:
        print("Thank you for using the banking system.")
        break

    else:
        print("Invalid choice. Please try again.")