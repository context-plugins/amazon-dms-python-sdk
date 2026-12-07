from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthType(str, Enum):
    """The authentication type you use to access the MongoDB source endpoint. When when set to "no", user name and
    password parameters are not used and can be empty."""

    NO = "no"
    PASSWORD = "password"

    __str__ = str.__str__


AuthTypeOrStr: TypeAlias = Annotated[AuthType | str, open_enum_validator(AuthType)]
