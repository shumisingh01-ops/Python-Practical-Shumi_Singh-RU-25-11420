# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 3 | Question: 3.1
# Multi-account banking application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, balance=0):
        self._account_number = account_number  # protected attribute
        self.owner = owner
        self.__balance = balance              # private attribute
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(number):
        return number.isdigit() and len(number) == 6

    def deposit(self, amount):
        if amount <= 0:
            print("Enter an amount greater than zero.")
            return
        self.__balance += amount
        self.history.append(f"Deposited: {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter an amount greater than zero.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrawn: {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer not possible.")
        else:
            self.__balance -= amount
            other.__balance += amount
            self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
            other.history.append(f"Received {amount:.2f} from {self._account_number}")
            print("Transfer successful.")

    def show_balance(self):
        print(f"{self.owner}'s balance: Rs. {self.__balance:.2f}")

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

accounts = {}

while True:
    print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Check balance 6.Transaction history 7.Update interest rate 0.Exit")
    choice = input("Choice: ")

    if choice == "0":
        break
    elif choice == "1":
        number = input("Enter 6-digit account number: ")
        if not BankAccount.validate_account(number) or number in accounts:
            print("Invalid or already used account number.")
        else:
            owner = input("Account holder name: ")
            accounts[number] = BankAccount(number, owner)
            print("Account created.")
    elif choice in ["2", "3", "4", "5", "6"]:
        number = input("Enter account number: ")
        if number not in accounts:
            print("Account not found.")
            continue
        account = accounts[number]
        if choice == "2":
            account.deposit(float(input("Amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Amount: ")))
        elif choice == "4":
            target = input("Receiver account number: ")
            if target in accounts:
                account.transfer(accounts[target], float(input("Amount: ")))
            else:
                print("Receiver account not found.")
        elif choice == "5":
            account.show_balance()
        else:
            print("History:", account.history)
    elif choice == "7":
        rate = float(input("New annual interest rate (e.g. 0.05): "))
        BankAccount.update_interest_rate(rate)
        print("Interest rate updated.")
    else:
        print("Invalid choice.")

print("Total accounts created:", BankAccount.total_accounts)
