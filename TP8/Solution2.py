from abc import ABC, abstractmethod


class BankAccount(ABC):
    def __init__(self, balance: float = 0.0) -> None:
        self._validate_number(balance, "Balance")
        
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        
        self.balance = float(balance)

    @staticmethod
    def _validate_number(value: float, label: str) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError(f"{label} must be a numeric value.")

    @abstractmethod
    def deposit(self, amount: float) -> float:
        pass

    @abstractmethod
    def withdraw(self, amount: float) -> float:
        pass

    def check_balance(self) -> float:
        return self.balance


class SavingAccount(BankAccount):
    def __init__(self, balance: float = 0.0, interest_rate: float = 0.02) -> None:
        super().__init__(balance)
        self._validate_number(interest_rate, "Interest rate")
        
        if interest_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        
        self.interest_rate = interest_rate

    def deposit(self, amount: float) -> float:
        self._validate_number(amount, "Deposit amount")
        
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        
        return self.balance

    def withdraw(self, amount: float) -> float:
        self._validate_number(amount, "Withdrawal amount")
        
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        
        if amount > self.balance:
            raise ValueError("Insufficient balance in SavingAccount.")
        
        self.balance -= amount
        
        return self.balance

    def apply_interest(self) -> float:
        self.balance += self.balance * self.interest_rate
        return self.balance


class CurrentAccount(BankAccount):
    def deposit(self, amount: float) -> float:
        self._validate_number(amount, "Deposit amount")
        
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        self._validate_number(amount, "Withdrawal amount")
        
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        
        if amount > self.balance:
            raise ValueError("Insufficient balance in CurrentAccount.")
        
        self.balance -= amount
        
        return self.balance

    

savings = SavingAccount(1000)
savings.deposit(500)
savings.withdraw(200)
savings.apply_interest()
print(f"Saving Account Balance: ${savings.check_balance():.2f}")

current = CurrentAccount(800)
current.deposit(200)
current.withdraw(300)
print(f"Current Account Balance: ${current.check_balance():.2f}")
