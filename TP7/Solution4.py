class Account:
    """A basic bank account with deposits and withdrawals."""

    def __init__(self, owner, balance=0):
        if not 0 <= balance < float("inf"):
            raise ValueError("Starting balance must be finite and non-negative.")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if not 0 < amount < float("inf"):
            raise ValueError("Amount must be finite and positive.")
        self.balance += amount

    def withdraw(self, amount):
        if not 0 < amount < float("inf"):
            raise ValueError("Amount must be finite and positive.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount


class SavingsAccount(Account):
    """An account that earns interest on its balance."""

    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        if not 0 <= interest_rate < float("inf"):
            raise ValueError("Interest rate must be finite and non-negative.")
        self.interest_rate = interest_rate

    def calculate_interest(self):
        """Return the interest amount using a percentage such as 5 for 5%."""
        return self.balance * self.interest_rate / 100


class CurrentAccount(Account):
    """An account that can go below zero up to its overdraft limit."""

    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        if not 0 <= overdraft_limit < float("inf"):
            raise ValueError("Overdraft limit must be finite and non-negative.")
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        """Override the withdrawal rule to allow an overdraft."""
        if not 0 < amount < float("inf"):
            raise ValueError("Amount must be finite and positive.")
        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Withdrawal exceeds the overdraft limit.")
        self.balance -= amount


if __name__ == "__main__":
    savings = SavingsAccount("Visal", 2000, 5)
    print("Savings Account")
    print(f"Owner: {savings.owner}")
    print(f"Balance: {savings.balance}")
    print(f"Interest Rate: {savings.interest_rate}%")
    print(f"Interest: {savings.calculate_interest():g}")

    current = CurrentAccount("Dara", 2000, 500)
    print("\nCurrent Account")
    print(f"Owner: {current.owner}")
    print(f"Balance: {current.balance}")
    print(f"Overdraft Limit: {current.overdraft_limit}")

    savings.deposit(300)
    savings.withdraw(100)
    assert savings.balance == 2200

    current.withdraw(2500)
    assert current.balance == -500
