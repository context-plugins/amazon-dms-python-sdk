from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SslModeIbmDb2LuwDataProviderSettings(str, Enum):
    """The SSL mode used to connect to the DB2 LUW data provider. The default value is none. Valid Values: none and
    verify-ca."""

    NONE = "none"
    REQUIRE = "require"
    VERIFY_CA = "verify-ca"
    VERIFY_FULL = "verify-full"

    __str__ = str.__str__


SslModeIbmDb2LuwDataProviderSettingsOrStr: TypeAlias = Annotated[
    SslModeIbmDb2LuwDataProviderSettings | str, open_enum_validator(SslModeIbmDb2LuwDataProviderSettings)
]
