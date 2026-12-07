from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationMethod(str, Enum):
    """This attribute allows you to specify the authentication method as "iam auth"."""

    PASSWORD = "password"
    IAM = "iam"

    __str__ = str.__str__


AuthenticationMethodOrStr: TypeAlias = Annotated[AuthenticationMethod | str, open_enum_validator(AuthenticationMethod)]
