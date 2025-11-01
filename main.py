
balance = 0
withdrawal = 0
deposit = 0
exit_operation = False

while not exit_operation:
    print("Welcome to this ATM. These are the transactions you can perform.")
    print(
        """\t1. Check your balance
        2. Withdraw
        3. Deposit
        4. Exit""")

    option = int(input("Choose an option from the menu: "))
    if option == 1:
        print(f"Your balance is ${balance:.2f}\n")
    elif option == 2:
        if withdrawal < balance:
            withdrawal = float(input("How much do you wish to withdraw? "))
            balance -= withdrawal
            print("successful transaction\n")
        else:
            print("You don't have enough money!\n")
    elif option == 3:
        deposit = float(input("How much do you want to deposit? "))
        if deposit > 0:
            balance += deposit
            print("successful transaction\n")
    elif option == 4:
        print("Thank you for using this ATM")
        exit_operation = True
    else:
        print("Invalid option, please try again.")

