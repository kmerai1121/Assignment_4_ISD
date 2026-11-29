"""Transaction types supported by the application"""

__author__ = "Kavya Merai"
__version__ = "1.0.0"

from enum import Enum
class TransactionType(Enum) : 
    DEPOSIT = "Deposit"
    WITHDRAW = "Withdraw"