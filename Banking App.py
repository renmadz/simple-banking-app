#Banking App

balance = 0

while True:
    print("Welcome to the Bank.")
    print("[1] Deposit.")
    print("[2] Withdraw.")
    print("[3] Check Balance.")
    print("[4] Exit.")

    choice = float(input("Please select an operation 1-4: "))

    if choice == 1:
        amount = float(input("Please enter amount to be deposited: "))
        balance += amount
        print(amount, "succesfully deposited.\n")
    elif choice == 2:
        amount = float(input("Please enter amount to be withdrawn: "))
        balance -= amount
        print(amount, "successfully withdrawn.\n")
    elif choice == 3:
        print("Current Balance is:", balance)
        print("")
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid input! Please select a number from 1-4.\n")
