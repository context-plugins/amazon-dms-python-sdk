from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SslModeOracleDataProviderSettings(str, Enum):
    """The SSL mode used to connect to the Oracle data provider. The default value is none."""

    NONE = "none"
    REQUIRE = "require"
    VERIFY_CA = "verify-ca"
    VERIFY_FULL = "verify-full"

    __str__ = str.__str__


SslModeOracleDataProviderSettingsOrStr: TypeAlias = Annotated[
    SslModeOracleDataProviderSettings | str, open_enum_validator(SslModeOracleDataProviderSettings)
]
