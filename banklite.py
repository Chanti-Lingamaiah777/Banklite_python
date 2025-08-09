import json

class Account:
    def __init__(self, id, name, balance=0):
        self.id = id
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.balance += amount
        self.transactions.append(f"Deposited ₹{amount}")
        print("Amount deposited successfully.")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive.")
            return False
        if amount > self.balance:
            print("Insufficient balance.")
            return False
        self.balance -= amount
        self.transactions.append(f"Withdrew ₹{amount}")
        print("Amount withdrawn successfully.")
        return True

    def get_balance(self):
        return self.balance

    def get_history(self):
        return self.transactions

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance,
            "transactions": self.transactions
        }

    @staticmethod
    def from_dict(data):
        account = Account(data["id"], data["name"], data.get("balance", 0))
        account.transactions = data.get("transactions", [])
        return account


class Bank:
    def __init__(self):
        self.accounts = []
        self.next_id = 1

    def create_account(self, name, initial_balance=0):
        account = Account(self.next_id, name, initial_balance)
        if initial_balance > 0:
            account.transactions.append(f"Initial deposit ₹{initial_balance}")
        self.accounts.append(account)
        print(f"Account created successfully! Account ID: {account.id}")
        self.next_id += 1
        return account

    def find_account_by_id(self, id):
        for account in self.accounts:
            if account.id == id:
                return account
        return None

    def deposit_to_account(self, id, amount):
        account = self.find_account_by_id(id)
        if account:
            return account.deposit(amount)
        else:
            print("Account not found.")
            return False

    def withdraw_from_account(self, id, amount):
        account = self.find_account_by_id(id)
        if account:
            return account.withdraw(amount)
        else:
            print("Account not found.")
            return False

    def show_account_details(self, id):
        account = self.find_account_by_id(id)
        if account:
            print(f"--- Account ID: {account.id} ---")
            print(f"Name: {account.name}")
            print(f"Balance: ₹{account.get_balance()}")
            print("Transaction History:")
            if account.get_history():
                for txn in account.get_history():
                    print(" -", txn)
            else:
                print(" No transactions yet.")
        else:
            print("Account not found.")

    def save_to_file(self, filename="bank.json"):
        data = {
            "next_id": self.next_id,
            "accounts": [acc.to_dict() for acc in self.accounts]
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print("Data saved to file.")

    def load_from_file(self, filename="bank.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            self.next_id = data.get("next_id", 1)
            self.accounts = [Account.from_dict(acc) for acc in data.get("accounts", [])]
            print("Data loaded successfully.")
        except FileNotFoundError:
            print("No previous data found. Starting fresh.")


def read_int(prompt):
    while True:
        val = input(prompt)
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid number.")

def main():
    bank = Bank()
    bank.load_from_file()

    while True:
        print("\n=== BankLite Console ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View Account Details")
        print("5. Save Data")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            name = input("Enter account holder name: ").strip()
            initial = read_int("Enter initial deposit amount (₹): ")
            bank.create_account(name, initial)

        elif choice == '2':
            id = read_int("Enter account ID: ")
            amount = read_int("Enter deposit amount: ")
            bank.deposit_to_account(id, amount)

        elif choice == '3':
            id = read_int("Enter account ID: ")
            amount = read_int("Enter withdraw amount: ")
            bank.withdraw_from_account(id, amount)

        elif choice == '4':
            id = read_int("Enter account ID: ")
            bank.show_account_details(id)

        elif choice == '5':
            bank.save_to_file()

        elif choice == '6':
            bank.save_to_file()
            print("Thank you for using BankLite!")
            break

        else:
            print("Invalid choice. Please select from 1 to 6.")


if __name__ == "__main__":
    main()
