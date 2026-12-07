from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationMethodMicrosoftSqlServerSettings(str, Enum):
    """Specifies the authentication method to be used with Microsoft SQL Server."""

    PASSWORD = "password"
    KERBEROS = "kerberos"

    __str__ = str.__str__


AuthenticationMethodMicrosoftSqlServerSettingsOrStr: TypeAlias = Annotated[
    AuthenticationMethodMicrosoftSqlServerSettings | str,
    open_enum_validator(AuthenticationMethodMicrosoftSqlServerSettings),
]
