# Challenge 2 — Bank account with history

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance
        self.history = [("open", balance)]

    # Read-only balance property
    @property 
    def balance(self):
        return self._balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self._balance += amount
        self.history.append(("deposit", amount))

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self._balance:
            raise ValueError(
                f"Insufficient funds: balance is {self._balance}"
            )

        self._balance -= amount
        self.history.append(("withdraw", amount))

    # Generate account statement
    def statement(self):
        lines = [f"Statement for {self.owner}"]

        for kind, amount in self.history:
            lines.append(f"{kind} {amount:,.2f}")

        lines.append(f"balance {self._balance:,.2f}")

        return "\n".join(lines)


# Create account
account = BankAccount("Asha", 1000)

# Deposit
account.deposit(90)

# Withdraw
account.withdraw(700)

# Try invalid withdrawal
try:
    account.withdraw(10000)
except ValueError as e:
    print("Rejected:", e)

# Try invalid deposit
try:
    account.deposit(-50)
except ValueError as e:
    print("Rejected:", e)

# Print statement
print(account.statement())
