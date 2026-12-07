from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SslMode(str, Enum):
    """The Secure Sockets Layer (SSL) mode to use for the SSL connection. The default is none"""

    NONE = "none"
    REQUIRE = "require"
    VERIFY_CA = "verify-ca"
    VERIFY_FULL = "verify-full"

    __str__ = str.__str__


SslModeOrStr: TypeAlias = Annotated[SslMode | str, open_enum_validator(SslMode)]
