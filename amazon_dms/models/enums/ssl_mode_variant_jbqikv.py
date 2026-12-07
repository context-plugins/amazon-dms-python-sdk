from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SslModeVariantJbqikv(str, Enum):
    """The SSL mode used to connect to the endpoint. The default value is none."""

    NONE = "none"
    REQUIRE = "require"
    VERIFY_CA = "verify-ca"
    VERIFY_FULL = "verify-full"

    __str__ = str.__str__


SslModeVariantJbqikvOrStr: TypeAlias = Annotated[SslModeVariantJbqikv | str, open_enum_validator(SslModeVariantJbqikv)]
