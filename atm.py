from datetime import datetime

class ATM:
    def __init__(self, pin, balance=0):
        self.pin = pin
        self.balance = balance
        self.transaction_history = []
        self.logged_in = False

    def login(self, pin_attempt):
        if pin_attempt == self.pin:
            self.logged_in = True
            print("✅ Login successful. Welcome!")
        else:
            print("❌ Incorrect PIN.")

    def check_balance(self):
        if self.logged_in:
            print(f"💰 Your current balance is: ${self.balance:.2f}")
            self._log_transaction("Checked balance")
        else:
            print("❌ Please login first.")

    def deposit(self, amount):
        if self.logged_in:
            if amount > 0:
                self.balance += amount
                print(f"✅ Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
                self._log_transaction(f"Deposited ${amount:.2f}")
            else:
                print("❌ Invalid deposit amount.")
        else:
            print("❌ Please login first.")

    def withdraw(self, amount):
        if self.logged_in:
            pin_attempt = int(input("🔐 Enter your PIN to confirm withdrawal: "))
            if pin_attempt != self.pin:
                print("❌ Incorrect PIN. Withdrawal cancelled.")
                return
            if 0 < amount <= self.balance:
                self.balance -= amount
                print(f"✅ Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
                self._log_transaction(f"Withdrew ${amount:.2f}")
            else:
                print("❌ Insufficient funds or invalid amount.")
        else:
            print("❌ Please login first.")

    def change_pin(self, old_pin, new_pin):
        if self.logged_in:
            if old_pin == self.pin:
                self.pin = new_pin
                print("✅ PIN changed successfully.")
                self._log_transaction("Changed PIN")
            else:
                print("❌ Incorrect old PIN.")
        else:
            print("❌ Please login first.")

    def show_transaction_history(self):
        if self.logged_in:
            print("📜 Transaction History:")
            for transaction in self.transaction_history:
                print(f"- {transaction}")
        else:
            print("❌ Please login first.")

    def _log_transaction(self, description):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transaction_history.append(f"{description} on {timestamp}")


# 🔓 Initialize ATM and login
atm = ATM(pin=1234, balance=500)

print("🔐 Welcome to ATM Machine")
while not atm.logged_in:
    pin_input = int(input("Enter your 4-digit PIN to login: "))
    atm.login(pin_input)

# 📋 ATM Main Menu
while True:
    print("\n🏧 ATM Menu:")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Change PIN")
    print("5. View Transaction History")
    print("6. Exit")

    choice = input("👉 Choose an option: ")

    if choice == "1":
        atm.check_balance()
    elif choice == "2":
        amount = float(input("💵 Enter deposit amount: "))
        atm.deposit(amount)
    elif choice == "3":
        amount = float(input("💸 Enter withdrawal amount: "))
        atm.withdraw(amount)
    elif choice == "4":
        old_pin = int(input("🔁 Enter current PIN: "))
        new_pin = int(input("🔑 Enter new PIN: "))
        atm.change_pin(old_pin, new_pin)
    elif choice == "5":
        atm.show_transaction_history()
    elif choice == "6":
        print("👋 Thank you for using the ATM. Goodbye!")
        break
    else:
        print("❌ Invalid choice. Please try again.")
