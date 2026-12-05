'''2. Problem Statement: Develop a simple ATM application using Python data types, strings, lists, tuples, while loops, for loops, and nested conditional statements.
Requirements: 
1. Get the customer's name. 
2. Store the ATM PIN as an integer. 
3. Set the initial bank balance to ₹10,000. 
4. Allow the customer a maximum of 3 PIN attempts using a while loop. 
5. If the PIN is correct, 
display the following menu: 
       5. Check Balance 
       6. Deposit Money 
       7. Withdraw Money
       8. Mini Statement 
       9. Exit 
6. Use while loop to allow multiple transactions. 
7. Use if-elif-else to perform the selected operation.
8. Use nested if to check:
       ○ Whether the withdrawal amount is valid. 
       ○ Whether sufficient balance is available. 
9. Store transaction details in a list. 
10. Convert transaction history into a tuple. 
11. Use a for loop to display the mini statement.
12. Display the final account balance. '''
#----------------------------------------------------------------------------------------------------#
customer_name = str(input("Enter your Name: "))
ATM_Pin = 5555
balance = 10000
attempt = 0
history = []
login = False

while attempt < 3:
    user_pin = int(input("Enter Your 4 digit Pin: "))
    if user_pin == ATM_Pin:
        print(f"Welcome {customer_name} to Gopi's bank")
        login = True
        break
    else:
        attempt = attempt + 1
        print(f"Your Pin is wrong. Attempts left: {3 - attempt} out of 3")

if login == True:
    while True:
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your Balance is: ₹", balance)

        elif choice == 2:
            amount = int(input("Enter deposit amount: "))
            if amount > 0:
                balance = balance + amount
                history.append(f"Deposited ₹{amount}")
                print("Your money is deposited")
            else:
                print("Enter valid amount")

        elif choice == 3:
            amount = int(input("Enter withdraw amount: "))
            if amount > 0:
                if amount <= balance:
                    balance = balance - amount
                    history.append(f"Withdrawn ₹{amount}")
                    print("Please collect your cash")
                else:
                    print("Insufficient balance")
            else:
                print("Enter valid amount")

        elif choice == 4:
            print(" Mini Statement")
            final_history = tuple(history)
            for item in final_history:
                print(item)

        elif choice == 5:
            print("Thank you for visiting!")
            break

        else:
            print("Invalid choice")

    print("Final Balance: ₹", balance)
else:
    print("Card Blocked!")
