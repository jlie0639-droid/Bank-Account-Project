# ============================ MY SOLUTIONS ============================
# Author: JULIET IKE
# Date: 21st December 2026
#
# PROBLEM 1: (old app) It works with only one account at a time.
#solved by using a dictionary to store multiple accounts and saving/loading them from a file.
#   - Temporary solution: replaced `user = None` with an `accounts`
#     dictionary. Each account is stored under its account number.
#   - Permanent solution: added save_accounts() and load_accounts()
#     with the json module. Accounts are saved in accounts.json and
#     loaded again when the app starts.
#   - Added to_dict() to turn an account into data that can be saved,
#     and changed __init__ so a saved account can be rebuilt.
#
# PROBLEM 2: (old app) Had No option to create, verify and reset a PIN.
#   - Added create_pin(), verify_pin() and reset_pin().
#   - The PIN is asked for in deposit, withdraw, balance, account
#     info, history and transfer.
#   - The PIN is scrambled with hashlib (hash_pin), so it is not
#     saved as plain text.
#   - An account locks after 3 wrong PINs (failed_attempts).
#
# PROBLEM 3: Exceptions are not handled.
#   - deposit() and withdrawal() raise a ValueError for an amount that
#     is too small, too big, or more than the balance.
#   - The menu uses try/except to show a message instead of crashing.
#   - The name must have letters only, and wrong number inputs are caught.
#
# PROBLEM 4:(old app) Had No option to view account information.
#   - Added show_info() (option 5).
#
# EXTRA THINGS I ADDED:
#   - Transaction history with date and time (option 7)
#   - Amounts shown with commas
#   - Minimum and maximum amounts
#   - Transfer money, with labels in the history (option 8)
#   - Security question to reset a forgotten PIN (option 9). The answer
#     is scrambled too.
#   - A check so two accounts never get the same account number



import json                                                                 #USE TO SAVE THE ACCOUNTS IN A FILE 

import hashlib                                                             #USE TO HASH THE PIN
                            
import secrets                                                        # Use to generate a random account number

from datetime import datetime                                            #  To keep records of time

                
                  
                                                                # THE CLASS FOR THE BANK APP

def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()

class BankAccount:
    bank_name = "First Bank Plc."
    minimum_amount = 100
    maximum_amount = 50000000
    def __init__(self, full_name, account_number=None, balance=0, pin=None, history=None, failed_attempts=0, security_question=None,
                 security_answer=None):
        self.full_name = full_name
        self.account_number = account_number or secrets.randbits(32)
        self.balance = balance
        self.pin = pin
        self.history = history or []
        self.failed_attempts = failed_attempts
        self.security_question = security_question
        self.security_answer = security_answer


       

    
    def deposit(self, amount, note="Deposit"):                                    #FOR THE DEPOSIT
        if amount < self.minimum_amount: 
            raise ValueError(f"Minimum amount is {self.minimum_amount} naira.") 
        if amount > self.maximum_amount:
            raise ValueError(f"Maximum amount is {self.maximum_amount:,} naira.")
        self.balance += amount
        self.history.append(f"{datetime.now():%d-%b-%Y %H:%M} {note}: +{amount:,.2f}")
        print(
            f"Credit alert: Your account - {self.account_number} "
            f"has been credited with {amount:,.2f} naira."
        )
        input('\nPlease press Enter key to continue ') 
 

                                        
    def withdrawal(self, amount, note="Withdrawal"):                          # FOR THE WITHDRAWAL AND BALANCE
        if amount < self.minimum_amount:
            raise ValueError (f"Minimum amount is {self.minimum_amount:,} naira.")
        if amount > self. maximum_amount:
            raise ValueError(f"Maximum amount is {self.maximum_amount:,} naira.")    
        if amount > self.balance:
            raise ValueError ("Insufficient balance.")   
        self.balance -= amount
        self.history.append(f"{datetime.now():%d-%b-%Y %H:%M} {note}: -{amount:,.2f}")
        print(f'Debit alert: {amount:,.2f} naira was debited from {self.account_number}')
        input('\nPlease press Enter key to continue ')         

    def check_balance(self):                                                #  CHECKING THE BALANCE
        print(f'Dear {self.full_name} \nYour account balance is: {self.balance:,.2f}')           
        input('\nPlease press Enter key to continue ') 


    def show_info(self):                                        #TO SHOW THE ACCOUNT INFORMATION
        print(f'Account name: {self.full_name}')
        print(f'Account number: {self.account_number}')
        input('\nPlease press Enter key to continue ')

    def to_dict(self):                                   #TO CONVERT THE ACCOUNT INFORMATION TO A DICTIONARY FOR SAVING IN A FILE
        return {
            "full_name": self.full_name,
            "account_number": self.account_number,
            "balance": self.balance,
            "pin": self.pin,
            "history": self.history,
            "failed_attempts": self.failed_attempts,
            "security_question": self.security_question,
            "security_answer": self.security_answer,

        }

    def show_history(self):                                     #TO SHOW TRANSACTION HISTORY 
        if not self.history:
            print("No transactions yet!.")
        else:
            for item in self.history:
                print(item)
        input('\nPlease press enter key to continue ')            


    def create_pin(self, pin):                                      # FOR PIN CREATION
        if pin.isdigit() and len(pin) == 4:
            self.pin = hash_pin(pin)
            return True
        return False

    def verify_pin(self, pin):                                       #FOR PIN VERIFICATION and will lovk accts if wrong pin has 3 failed attempts  
        if self.failed_attempts >= 3:
           print("This account is locked. Please contact the bank.")
           return False
        if self.pin == hash_pin(pin):
            if self.failed_attempts != 0:
                self.failed_attempts = 0
                save_accounts()
            return True
        self.failed_attempts += 1
        save_accounts()
        if self.failed_attempts >= 3:
            print("Too many wrong PINs. This account is now locked.")
        return False    


    def reset_pin(self, old_pin, new_pin):                            #FOR PIN RESET
        if self.verify_pin(old_pin):
            return self.create_pin(new_pin)
        return False

    def set_security_question(self, question, answer):
        self.security_question = question
        self.security_answer = hash_pin(answer.strip().lower())

    def forgot_pin_reset(self, answer, new_pin):
        if self.security_answer is None:
            return False
        if self.security_answer == hash_pin(answer.strip().lower()):
            if self.create_pin(new_pin):
                self.failed_attempts = 0
                return True
        return False


def save_accounts():                                       # FOR SAVING THE ACCOUNT IN A FILE
    data = []
    for account in accounts.values():
        data.append(account.to_dict())
    with open("accounts.json", "w") as file:
        json.dump(data, file, indent=2)


def load_accounts():                                         # TO LOAD THE ACCOUNT FROM A FILE
    try:
        with open("accounts.json", "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    loaded = {}
    for item in data:
        account = BankAccount(
            item["full_name"],
            item["account_number"], 
            item["balance"],
            item["pin"],
            item["history"],
            item.get("failed_attempts", 0),
            item.get("security_question"),
            item.get("security_answer"),

        )
        loaded[account.account_number] = account
    return loaded


accounts = load_accounts()

                     #THE MENU FOR THE BANK APP



while True:            
        print()
        print(' WELCOME TO "FIRST BANK PLC" '.center(80, '*'))
        print(f'\nPlease pick a number:')
        print("1. Open an account")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Check balance")
        print("5. View account information")
        print("6. Reset PIN")
        print("7. View transaction history")
        print("8. Transfer money")
        print("9. Forgot PIN")  
        print('0. Quit')        

        try:
            num = int(input("Your choice please: "))
        except ValueError:
             print("Invalid input")
             continue

                                            
        if num == 1:
            name = input("Please enter your full name: ")
            while not name.replace(" ", "").isalpha():
                print("Name must have letters only.")
                name = input("Please enter your full name: ")
            user = BankAccount(name)
            while user.account_number in accounts:
                user.account_number = secrets.randbits(32)
            print(
                f"\nWelcome {user.full_name}:"
                f"\nThank you for choosing {user.bank_name}"
                f"\nYour account number is: {user.account_number}"
            )
            input('\nPlease press Enter key to continue ')
            accounts[user.account_number] = user
            while True:
                pin = input("Please create a 4-digit PIN: ")
                if user.create_pin(pin):
                    print("PIN created successfully.")
                    break
                print("PIN must be exactly 4 digits. Please try again.")
            question = input("Create a security question (for a forgotten PIN): ")
            while not question.strip():
                print("The question cannot be empty.")
                question = input("Create a security question (for a forgotten PIN): ")
            answer = input("Type the answer: ")
            while not answer.strip():
                print("The answer cannot be empty.")
                answer = input("Type the answer: ")
            user.set_security_question(question, answer)    
            save_accounts()
       
        elif num == 2:

            try:
                account_num = int(input("Please enter your account number: "))
                amount = float(input("Please enter the amount to deposit: "))
            except ValueError:
                print("please enter a valid number")
                continue
            user = accounts.get(account_num)
            if user is None:
               print("account number does not match a user")
            else:
                pin = input("Please enter your PIN: ")
                if user.verify_pin(pin):
                    try:
                       user.deposit(amount)
                       save_accounts()
                    except ValueError as error:
                        print(error)   
                else:
                    print("Wrong PIN")
                 

            
        elif num == 3:
           
            try:
                account_num = int(input("Please enter your account number: "))
                amount = float(input("Please enter the amount to withdraw: "))
            except ValueError:
                print("please enter a valid number")
                continue
            user = accounts.get(account_num)
            if user is None:
                print("Account number does not match a user")
            else:
                pin = input("Please enter your PIN: ")
                if user.verify_pin(pin):
                    try:
                        user.withdrawal(amount)
                        save_accounts()
                    except ValueError as error:
                        print(error)
                else:        
                    print("Wrong PIN! try again.")
                 


        elif num == 4:
            try:
                account_num =int(input("Please enter your account number: "))
            except ValueError:
                print("please enter a valid number")
                continue
            user = accounts.get(account_num)
            if user is None:
                print("Account number does not match user")
            else:
                pin = input("Please enter your PIN: ")
                if user.verify_pin(pin):
                    user.check_balance()
                else:
                    print("Wrong PIN")
                 

        elif num == 5:
            try:
                account_num = int(input("Please enter your account number: "))
            except ValueError:
                print("please enter a valid number")
                continue
            user = accounts.get(account_num)
            if user is None:
                print("Account number does not match a user")
            else:
                pin = input("Please enter your PIN: ")
                if user.verify_pin(pin):
                    user.show_info()
                else:
                    print("Wrong PIN")

        elif num == 6:
            try:
                account_num = int(input("Please enter your account number: "))
            except ValueError:
                print("please enter a valid number")
                continue
            user = accounts.get(account_num)
            if user is None:
                print("Account number does not match a user")
            else:
                old_pin = input("Please enter your old PIN: ")
                new_pin = input("Please enter your new 4-digit PIN: ")
                if user.reset_pin(old_pin, new_pin):
                    print("PIN changed successfully.")
                    save_accounts()
                else:
                    print("PIN not changed. Check your old PIN, and make sure the new PIN has 4 digits.")


        elif num == 7:
            try:
                account_num = int(input("Please enter your account number:  "))
            except ValueError:
                print("please enter a valid number")
                continue    
            user = accounts.get(account_num)
            if user is None:
                print("Account number does not match a user")
            else:
                pin = input("Please enter your PIN: ") 
                if user.verify_pin(pin):
                    user.show_history()  
                else:
                    print("Wrong PIN")     



        elif num == 8:
            try:
                account_num = int(input("Please enter your account number: "))
                receiver_num = int(input("Please enter the receiver's account number: "))
                amount = float(input("Please enter the amount to transfer: "))
            except ValueError:
                print("please enter a valid number")
                continue
            sender = accounts.get(account_num)
            receiver = accounts.get(receiver_num)
            if sender is None or receiver is None:
                print("Account number does not match a user")
            elif sender is receiver:
                print("You cannot transfer to your own account.")
            else:
                pin = input("Please enter your PIN: ")
                if sender.verify_pin(pin):
                    try:
                        sender.withdrawal(amount, f"Transfer to {receiver.full_name}")
                        receiver.deposit(amount, f"Transfer from {sender.full_name}")    
                        save_accounts()
                    except ValueError as error:
                        print(error)
                else:
                    print("Wrong PIN")  


        elif num == 9:
            try:
                account_num = int(input("Please enter your account number: "))
            except ValueError:
                print("please enter a valid number")
                continue
            user = accounts.get(account_num)
            if user is None:
                print("Account number does not match a user")
            elif user.security_question is None:
                print("This account has no security question.")
            else:
                print(user.security_question)
                answer = input("Your answer: ")
                new_pin = input("Please enter your new 4-digit PIN: ")
                if user.forgot_pin_reset(answer, new_pin):
                    save_accounts()
                    print("PIN changed successfully.")
                else:
                    print("Reset failed. Wrong answer, or the new PIN is not 4 digits.")

        elif num == 0:
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid input please try again")
            continue