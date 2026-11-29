"""Account status enumeration"""

__author__ = "Kavya Merai"
__version__ = "1.0.0"

from enum import IntEnum

class AccountStatus(IntEnum):
    """Numeric statuses used by application"""
    ACTIVE = 1
    INACTIVE = 2
    CLOSED = 3
