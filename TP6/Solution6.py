from decimal import Decimal


class BankCustomer:
    """Track a customer's balance and validate transactions."""

    def __init__(self, name, customer_id, balance=0):
        self.__name = name
        self.__customer_id = customer_id
        self.__balance = self._as_money(balance)

    def get_name(self):
        return self.__name

    def get_customer_id(self):
        return self.__customer_id

    def get_balance(self):
        return self.__balance

    @staticmethod
    def _as_money(value):
        if isinstance(value, bool) or not isinstance(value, (int, float, Decimal)):
            raise TypeError("Money values must be numbers.")
        # Convert through text so Decimal reads 0.1 as exactly one tenth.
        value = Decimal(str(value))
        if not value.is_finite() or value < 0:
            raise ValueError("Money values must be finite and non-negative.")
        return value

    def _positive_amount(self, amount):
        amount = self._as_money(amount)
        if amount == 0:
            raise ValueError("Transaction amount must be greater than zero.")
        return amount

    def deposit(self, amount):
        self.__balance += self._positive_amount(amount)

    def _balance_after_withdrawal(self, amount):
        amount = self._positive_amount(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        return self.__balance - amount

    def withdraw(self, amount):
        self.__balance = self._balance_after_withdrawal(amount)

    def transfer(self, other, amount):
        """Move money to another account if the sender has enough funds."""
        if not isinstance(other, BankCustomer):
            raise TypeError("The recipient must be a BankCustomer.")
        if other is self or other.get_customer_id() == self.__customer_id:
            raise ValueError("Cannot transfer to the same account.")

        remaining_balance = self._balance_after_withdrawal(amount)
        # Update the sender's balance only after the deposit succeeds.
        other.deposit(amount)
        self.__balance = remaining_balance

    def __str__(self):
        return (
            f"Customer: {self.__name}\n"
            f"Customer ID: {self.__customer_id}\n"
            f"Balance: {self.__balance}"
        )


if __name__ == "__main__":
    visal = BankCustomer("Visal", "C001", 2000)
    dara = BankCustomer("Dara", "C002", 1200)
    lina = BankCustomer("Lina", "C003", 800)

    print("========== BANK CUSTOMER SYSTEM ==========")
    print(f"\nCustomer: {visal.get_name()}")
    print(f"Customer ID: {visal.get_customer_id()}")
    print(f"Initial Balance: {visal.get_balance()}")

    visal.deposit(500)
    print(f"\nDeposit: 500\nNew Balance: {visal.get_balance()}")

    visal.transfer(dara, 300)
    print(f"\nTransfer: 300\nRemaining Balance: {visal.get_balance()}")
    print(dara)

    lina.withdraw(100)
    print(f"\nWithdrawal: 100\n{lina}")
    print("\n========== TRANSACTION COMPLETED ==========")
