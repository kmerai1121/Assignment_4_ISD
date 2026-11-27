"""Transaction types supported by the application"""

from enum import Enum
class TransactionType(Enum) : 
    DEPOSIT = "Deposit"
    WITHDRAW = "Withdraw"