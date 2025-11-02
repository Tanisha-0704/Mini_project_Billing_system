# atm.py
def atm_simulator():
    # initial state (you can change these)
    pin = "1234"
    balance = 1000.00
    max_pin_attempts = 3

    print("Welcome to the Python ATM Simulator\n")

    # PIN entry with limited attempts using while loop + nested if/else
    attempts = 0
    authenticated = False
    while attempts < max_pin_attempts:
        entered = input("Enter your 4-digit PIN: ").strip()
        if entered == pin:
            authenticated = True
            print("PIN accepted. Access granted.\n")
            break
        else:
            attempts += 1
            remaining = max_pin_attempts - attempts
            if remaining > 0:
                print(f"Incorrect PIN. You have {remaining} attempt(s) left.\n")
            else:
                # nested if/else: runs when no attempts left
                print("Incorrect PIN. No attempts left. Card locked. Goodbye.")
                return  # exit program

    # Main menu loop
    while authenticated:
        print("----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Change PIN")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        # nested if/else structure to handle choices
        if choice == "1":
            # Check balance
            print(f"Your current balance is: ₹{balance:,.2f}\n")

        elif choice == "2":
            # Withdraw
            amount_str = input("Enter amount to withdraw: ").strip()
            # validate numeric and positive
            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("Enter an amount greater than 0.\n")
                else:
                    # nested if/else to check sufficient funds
                    if amount > balance:
                        print("Insufficient funds. Transaction cancelled.\n")
                    else:
                        # optional: simulate denominations check, fees, etc.
                        balance -= amount
                        print(f"Please collect your cash: ₹{amount:,.2f}")
                        print(f"New balance: ₹{balance:,.2f}\n")
            except ValueError:
                print("Invalid amount entered. Please enter numbers only.\n")

        elif choice == "3":
            # Deposit
            amount_str = input("Enter amount to deposit: ").strip()
            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("Enter an amount greater than 0.\n")
                else:
                    balance += amount
                    print(f"₹{amount:,.2f} deposited successfully.")
                    print(f"New balance: ₹{balance:,.2f}\n")
            except ValueError:
                print("Invalid amount entered. Please enter numbers only.\n")

        elif choice == "4":
            # Change PIN
            current = input("Enter current PIN: ").strip()
            if current == pin:
                new_pin = input("Enter new 4-digit PIN: ").strip()
                # basic validation: length and digits
                if len(new_pin) == 4 and new_pin.isdigit():
                    confirm = input("Confirm new PIN: ").strip()
                    if confirm == new_pin:
                        pin = new_pin
                        print("PIN changed successfully.\n")
                    else:
                        print("PINs do not match. PIN not changed.\n")
                else:
                    print("New PIN must be exactly 4 digits. PIN not changed.\n")
            else:
                print("Incorrect current PIN. Cannot change PIN.\n")

        elif choice == "5":
            # Exit
            print("Thank you for using the ATM. Have a nice day!")
            authenticated = False  # break menu loop
            break

        else:
            # invalid menu choice
            print("Invalid option. Please choose a number between 1 and 5.\n")


if __name__ == "__main__":
    atm_simulator()
