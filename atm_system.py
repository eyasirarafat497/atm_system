#atm_system
balance = 10000.0
user_pin = '6208'
attempts = 3
print("===Welcome to ATM system===")
while attempts > 0: #take input from user
    entered_pin = input("Enter your 4-digit PIN: ")
    if entered_pin == user_pin : #pin check
        while True:
            print('---MENU---')
            print('1. Check balance')
            print('2. Deposit Money')
            print('3. Withdraw Money')
            print('4. Exit')
            choice= input("Select an option from 1-4: ") #select menu pin
            if choice =='1': #balance check
                print(f"Your current balance is ${balance}")
            elif choice == '2': #deposit
                amount = float(input('Enter a amount to deposit: '))
                if amount <= 0:
                    print(" \nInvalid amount.")
                else:
                    balance += amount
                    print("\nSuccessfully deposit.")
                    print(f"Your current balance is ${balance:.2f}")
            elif choice =='3': #withdraw money
                amount = float(input("Enter a amount to withdraw : "))
                if amount > balance:
                    print(" \nInsufficient balance.")
                elif amount <=0:
                    print("Invalid amount.")
                else:
                    balance -= amount 
                    print("\nSuccessfully withdrawn.")
                    print(f"Your current balance is ${balance:.2f}")
            elif choice == '4': #exit from ATM
                print("\nThank you for using ATM system.")
                break
            else: 
                print("Please select a number between 1 and 4: ")
        break
    else:
            attempts -= 1
            if attempts >0:
                print(f"Wrong PIN,attempts left: {attempts}")
            else:
                attempts = 0
                print("\nYour account is locked.")
            