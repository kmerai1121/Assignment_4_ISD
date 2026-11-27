"""Account status enumeration"""

from enum import IntEnum

class AccountStatus(IntEnum):
    """Numeric statuses used by application"""
    ACTIVE = 1
    INACTIVE = 2
    CLOSED = 3
    