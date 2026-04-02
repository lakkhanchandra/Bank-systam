accounts = {}


while True:
    print("----Bank System----")
    print("1. Account Create")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Balance check")
    print("5. Exit")

    choice = input("Enter your choice:")
    if choice == "1":
        name = input("Please Enter your name:")
        account_number = input("Please Enter your account number:")
        balance = int(input("Enter your Balance:"))
        accounts[account_number] = balance
        print("Account created successfully\n ")

    elif choice == "2":
        accounts_number = input("Enter your account number:")
        amount = int(input("Enter your deposit amount:"))

        if accounts_number in accounts:
            accounts[accounts_number] += amount
            print("Your deposit is successful\n")
        else:
            print("Account not found\n")

    elif choice == "3":
        accounts_number = input("Enter your account number:")
        amount = int(input("Enter your withdraw amount:"))
        if accounts[accounts_number] >= amount:
            accounts[accounts_number] -= amount
            print("Your withdraw is successful")
        else:
            print("Not enough money")

    elif choice == "4":
        accounts_number = input("Enter your account number:")
        if accounts_number in accounts:
             print("balance", accounts[accounts_number])
        else:
            print("Account is not found")
    elif choice == "5":
        print("Thank you! ")
        break
    else:
        print("Invalid choice")