#                   Bank Introduction
print("Welcome to Kennedy Bank PLC")


#                   Account Storage
accounts = {
    "1001": {
        "name": "Kennedy",
        "pin": 1234,
        "balance": 20000,
        "history": []   # Transaction history list
    },

    "1002": {
        "name": "Amarachi",
        "pin": 2345,
        "balance": 30000,
        "history": []
    },

    "1003": {
        "name": "Maazi",
        "pin": 3456,
        "balance": 50000,
        "history": []
    }
}


#                       Account Login

while True:
    user_account = input("Enter account number: ")

    if user_account in accounts:
        break
    else:
        print("Invalid account number")


#                       PIN Validation

attempts = 3

while attempts > 0:

    user_pin = int(input("Enter your PIN: "))

    if user_pin == accounts[user_account]["pin"]:
        print(f"Welcome {accounts[user_account]['name']}")
        break

    else:
        attempts -= 1
        print(f"Wrong PIN. Attempts left: {attempts}")

if attempts == 0:
    print("Access denied")
    exit()



#                       Menu System

while True:

    print("""
    1. Check Balance
    2. Deposit
    3. Withdraw
    4. Transaction History
    5. Transfer
    6. Change PIN
    7. Exit
    """)

    user_input = input("Choose option: ")


    # CHECK BALANCE
    if user_input == "1":
        print(f"Your balance is ₦{accounts[user_account]['balance']}")


    # DEPOSIT
    elif user_input == "2":

        amount = int(input("Enter amount to deposit: "))

        accounts[user_account]["balance"] += amount

        # Save transaction
        accounts[user_account]["history"].append(
            f"Deposited ₦{amount}"
        )

        print("Deposit successful")
        print(f"New balance: ₦{accounts[user_account]['balance']}")


    # WITHDRAW
    elif user_input == "3":

        amount = int(input("Enter withdrawal amount: "))

        if amount > accounts[user_account]["balance"]:
            print("Insufficient balance")

        else:
            accounts[user_account]["balance"] -= amount

            accounts[user_account]["history"].append(
                f"Withdrew ₦{amount}"
            )

            print("Withdrawal successful")
            print(f"New balance: ₦{accounts[user_account]['balance']}")


    # TRANSACTION HISTORY
    elif user_input == "4":

        print("\nTransaction History")

        if len(accounts[user_account]["history"]) == 0:
            print("No transactions yet")

        else:
            for item in accounts[user_account]["history"]:
                print(item)


    # TRANSFER
    elif user_input == "5":

        receiver = input("Enter recipient account number: ")

        amount = int(input("Enter transfer amount: "))

        if amount > accounts[user_account]["balance"]:
            print("Insufficient balance")

        else:
            # Remove from sender
            accounts[user_account]["balance"] -= amount

            # Save history only
            accounts[user_account]["history"].append(
                f"Transferred ₦{amount} to {receiver}"
            )

            print("Transfer successful")


    # CHANGE PIN
    elif user_input == "6":

        old_pin = int(input("Enter old PIN: "))

        if old_pin == accounts[user_account]["pin"]:

            new_pin = int(input("Enter new PIN: "))

            confirm_pin = int(input("Confirm new PIN: "))

            if new_pin == confirm_pin:

                accounts[user_account]["pin"] = new_pin

                accounts[user_account]["history"].append(
                    "PIN changed successfully"
                )

                print("PIN changed successfully")

            else:
                print("PIN does not match")

        else:
            print("Wrong old PIN")


    # EXIT
    elif user_input == "7":
        print("Thank you for banking with us")
        break
    else:
        print("Invalid option")


    while True:
        choice = input("Another transaction? (yes/no): ").lower()

        if choice == "yes":
            break

        elif choice == "no":
            print("Thank you for banking with us")
            exit()

        else:
            print("Invalid input. Enter yes or no.")