from datetime import datetime
import json
import os
import random

DATA_FILE = "bank_data.json"


class BankAccount:

  def __init__(self, account_number, holder_name, pin, balance=0.0, history=None):
    self.account_number = account_number
    self.holder_name = holder_name
    self.pin = pin
    self.balance = float(balance)
    self.history = history if history is not None else []

  def _log_transaction(self, tx_type, amount, note=""):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    self.history.append({
        "timestamp": timestamp,
        "type": tx_type,
        "amount": amount,
        "balance_after": self.balance,
        "note": note,
    })

  def deposit(self, amount):
    if amount <= 0:
      raise ValueError("Deposit amount must be greater than zero.")
    self.balance += amount
    self._log_transaction("DEPOSIT", amount, "Cash/Online Deposit")
    return self.balance

  def withdraw(self, amount):
    if amount <= 0:
      raise ValueError("Withdrawal amount must be greater than zero.")
    if amount > self.balance:
      raise ValueError("Insufficient balance.")
    self.balance -= amount
    self._log_transaction("WITHDRAWAL", amount, "Cash/ATM Withdrawal")
    return self.balance

  def transfer(self, target_account, amount):
    if amount <= 0:
      raise ValueError("Transfer amount must be greater than zero.")
    if amount > self.balance:
      raise ValueError("Insufficient balance for transfer.")
    if target_account.account_number == self.account_number:
      raise ValueError("Cannot transfer money to the same account.")

    self.balance -= amount
    target_account.balance += amount

    self._log_transaction(
        "TRANSFER OUT",
        amount,
        f"To {target_account.holder_name} ({target_account.account_number})",
    )
    target_account._log_transaction(
        "TRANSFER IN",
        amount,
        f"From {self.holder_name} ({self.account_number})",
    )
    return self.balance

  def to_dict(self):
    return {
        "account_number": self.account_number,
        "holder_name": self.holder_name,
        "pin": self.pin,
        "balance": self.balance,
        "history": self.history,
    }

  @classmethod
  def from_dict(cls, data):
    return cls(
        account_number=data["account_number"],
        holder_name=data["holder_name"],
        pin=data["pin"],
        balance=data["balance"],
        history=data.get("history", []),
    )


class BankSystem:

  def __init__(self, storage_file=DATA_FILE):
    self.storage_file = storage_file
    self.accounts = {}
    self.load_data()

  def load_data(self):
    if os.path.exists(self.storage_file):
      try:
        with open(self.storage_file, "r", encoding="utf-8") as f:
          raw_data = json.load(f)
          for acc_num, acc_data in raw_data.items():
            self.accounts[acc_num] = BankAccount.from_dict(acc_data)
      except (json.JSONDecodeError, KeyError):
        print(
            "Warning: Corrupted data file detected. Starting with empty bank"
            " records."
        )
        self.accounts = {}

  def save_data(self):
    serialized = {
        acc_num: acc.to_dict() for acc_num, acc in self.accounts.items()
    }
    with open(self.storage_file, "w", encoding="utf-8") as f:
      json.dump(serialized, f, indent=4)

  def generate_account_number(self):
    while True:
      acc_num = str(random.randint(100000, 999999))
      if acc_num not in self.accounts:
        return acc_num

  def create_account(self, holder_name, pin, initial_deposit=0.0):
    if not holder_name.strip():
      raise ValueError("Account holder name cannot be empty.")
    if not (pin.isdigit() and len(pin) == 4):
      raise ValueError("PIN must be exactly 4 digits.")
    if initial_deposit < 0:
      raise ValueError("Initial deposit cannot be negative.")

    acc_num = self.generate_account_number()
    account = BankAccount(acc_num, holder_name.strip(), pin, initial_deposit)
    if initial_deposit > 0:
      account._log_transaction("DEPOSIT", initial_deposit, "Initial Deposit")

    self.accounts[acc_num] = account
    self.save_data()
    return account

  def authenticate(self, acc_num, pin):
    account = self.accounts.get(acc_num)
    if account and account.pin == pin:
      return account
    return None


def get_float_input(prompt):
  while True:
    try:
      return float(input(prompt).strip())
    except ValueError:
      print("Invalid input. Please enter a valid numeric amount.")


def account_dashboard(bank, account):
  while True:
    print("\n" + "=" * 45)
    print(f" Welcome, {account.holder_name} (Acc #: {account.account_number})")
    print("=" * 45)
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Funds")
    print("5. View Transaction History")
    print("6. Logout")

    choice = input("\nSelect an option (1-6): ").strip()

    if choice == "1":
      print(f"\nCurrent Balance: ₹{account.balance:,.2f}")

    elif choice == "2":
      amount = get_float_input("Enter amount to deposit: ₹")
      try:
        new_bal = account.deposit(amount)
        bank.save_data()
        print(f"Success! Deposited ₹{amount:,.2f}. New Balance: ₹{new_bal:,.2f}")
      except ValueError as e:
        print(f"Error: {e}")

    elif choice == "3":
      amount = get_float_input("Enter amount to withdraw: ₹")
      try:
        new_bal = account.withdraw(amount)
        bank.save_data()
        print(f"Success! Withdrew ₹{amount:,.2f}. New Balance: ₹{new_bal:,.2f}")
      except ValueError as e:
        print(f"Error: {e}")

    elif choice == "4":
      target_acc_num = input("Enter recipient's 6-digit account number: ").strip()
      target_account = bank.accounts.get(target_acc_num)
      if not target_account:
        print("Error: Recipient account not found.")
        continue

      amount = get_float_input(
          f"Enter amount to transfer to {target_account.holder_name}: ₹"
      )
      try:
        new_bal = account.transfer(target_account, amount)
        bank.save_data()
        print(
            f"Success! Transferred ₹{amount:,.2f} to"
            f" {target_account.holder_name}."
        )
        print(f"Remaining Balance: ₹{new_bal:,.2f}")
      except ValueError as e:
        print(f"Error: {e}")

    elif choice == "5":
      print("\n--- Transaction Statement ---")
      if not account.history:
        print("No transactions recorded yet.")
      else:
        print(
            f"{'Date & Time':<20} | {'Type':<13} | {'Amount':>10} |"
            f" {'Balance':>10} | Note"
        )
        print("-" * 78)
        for tx in account.history:
          print(
              f"{tx['timestamp']:<20} | {tx['type']:<13} |"
              f" ₹{tx['amount']:>9,.2f} | ₹{tx['balance_after']:>9,.2f} |"
              f" {tx['note']}"
          )

    elif choice == "6":
      print("Logging out...")
      break

    else:
      print("Invalid option. Please choose between 1 and 6.")


def main():
  bank = BankSystem()

  while True:
    print("\n" + "*" * 45)
    print("       PYTHON CONSOLE BANK SIMULATOR")
    print("*" * 45)
    print("1. Create New Account")
    print("2. Login to Existing Account")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == "1":
      print("\n--- Open a New Bank Account ---")
      name = input("Enter full name: ")
      pin = input("Set a 4-digit PIN: ").strip()
      initial_deposit = get_float_input("Enter initial deposit amount: ₹")

      try:
        account = bank.create_account(name, pin, initial_deposit)
        print("\nAccount created successfully!")
        print(f"Account Holder : {account.holder_name}")
        print(
            f"Account Number : {account.account_number} (Save this to log in!)"
        )
        print(f"Opening Balance: ₹{account.balance:,.2f}")
      except ValueError as e:
        print(f"Account Creation Failed: {e}")

    elif choice == "2":
      print("\n--- Account Login ---")
      acc_num = input("Enter your 6-digit account number: ").strip()
      pin = input("Enter your 4-digit PIN: ").strip()

      account = bank.authenticate(acc_num, pin)
      if account:
        account_dashboard(bank, account)
      else:
        print("Authentication Failed: Invalid account number or PIN.")

    elif choice == "3":
      print("Thank you for using Python Console Bank Simulator. Goodbye!")
      break

    else:
      print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
  main()