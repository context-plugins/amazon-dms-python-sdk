from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthTypeRedisSettings(str, Enum):
    """The type of authentication to perform when connecting to a Redis target. Options include none, auth-token, and
    auth-role. The auth-token option requires an AuthPassword value to be provided. The auth-role option requires
    AuthUserName and AuthPassword values to be provided."""

    NONE = "none"
    AUTH_ROLE = "auth-role"
    AUTH_TOKEN = "auth-token"

    __str__ = str.__str__


AuthTypeRedisSettingsOrStr: TypeAlias = Annotated[
    AuthTypeRedisSettings | str, open_enum_validator(AuthTypeRedisSettings)
]
