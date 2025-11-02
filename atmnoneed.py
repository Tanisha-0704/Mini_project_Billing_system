def atm_simulator():
    pin=94712
    blance=100903
    max_pin_attempts=4

    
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
    authenticated
    
