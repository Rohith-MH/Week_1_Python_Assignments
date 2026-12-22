correct_pin = "1234"
balance = 5000


def check_balance():
    print("Your current balance is Rs.", balance)


def deposit():
    global balance
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Amount deposited successfully!")
        print("Updated balance: Rs.", balance)
    else:
        print("Invalid deposit amount!")


def withdraw():
    global balance
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid withdrawal amount!")
    elif amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        print("Please collect your cash.")
        print("Remaining balance: Rs.", balance)


def atm_menu():
    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you for using our ATM!")
            break
        else:
            print("Invalid choice! Try again.")


print("WELCOME TO SIMPLE ATM")
pin = input("Enter your 4-digit PIN: ")

if pin == correct_pin:
    print("Login Successful!")
    atm_menu()
else:
    print("Incorrect PIN! Access Denied.")
