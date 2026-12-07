from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SslModeIbmDb2ZOsDataProviderSettings(str, Enum):
    """The SSL mode used to connect to the DB2 for z/OS data provider. The default value is none. Valid Values: none and
    verify-ca."""

    NONE = "none"
    REQUIRE = "require"
    VERIFY_CA = "verify-ca"
    VERIFY_FULL = "verify-full"

    __str__ = str.__str__


SslModeIbmDb2ZOsDataProviderSettingsOrStr: TypeAlias = Annotated[
    SslModeIbmDb2ZOsDataProviderSettings | str, open_enum_validator(SslModeIbmDb2ZOsDataProviderSettings)
]
