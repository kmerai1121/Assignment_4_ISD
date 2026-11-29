"""Bank account"""

__author__ = "Kavya Merai"
__version__ = "1.0.0"

from decimal import Decimal, InvalidOperation

from models.account_status import AccountStatus

class BankAccount:
    """Represents one bank account"""
    def __init__(self,
                 account_number: str,
                 client_number: str,
                 balance:str | Decimal,
                 status: AccountStatus):
        self.account_number = str(account_number)
        self.client_number = str(client_number)

        try:
            self.balance = Decimal(str(balance
            )).quantize(Decimal("0.01"))

        except (InvalidOperation, ValueError) as error:
            raise ValueError("Invalid account balnce.") from error

        self.status = AccountStatus(status)
        if self.balance < 0:
            raise ValueError("Account balance cannot be negative")

    @staticmethod
    def _valid_amount(amount: Decimal) -> Decimal:
        """Validate and format a transaction amount"""
        try:
            value = Decimal(str(amount)
            ).quantize(Decimal("0.01"))

        except (InvalidOperation, ValueError) as error:
            raise ValueError("Invalid transaction amount") from error

        if value <= 0:
            raise ValueError("Transaction amount must be greater than zero")
        return value

    def deposit(self, amount: Decimal) -> None:
        """Deposit money into an active account"""
        value = self._valid_amount(amount)
        if self.status != AccountStatus.ACTIVE:
            raise ValueError("Only active accounts can process transactions")
        self.balance += value

    def withdraw(self, amount: Decimal) -> None:
        """Withdraw money from an active account"""
        value = self._valid_amount(amount)
        if self.status != AccountStatus.ACTIVE:

            raise ValueError("Only active accounts can do transactions")

        if value > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= value