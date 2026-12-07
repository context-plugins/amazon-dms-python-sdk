from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationMethodOracleSettings(str, Enum):
    """Specifies the authentication method to be used with Oracle."""

    PASSWORD = "password"
    KERBEROS = "kerberos"

    __str__ = str.__str__


AuthenticationMethodOracleSettingsOrStr: TypeAlias = Annotated[
    AuthenticationMethodOracleSettings | str, open_enum_validator(AuthenticationMethodOracleSettings)
]
