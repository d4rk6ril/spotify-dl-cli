from enum import Enum, auto


class TokenRefreshStatus(Enum):
    NOT_REQUIRED = auto()
    RECOMMENDED = auto()
    REQUIRED = auto()
