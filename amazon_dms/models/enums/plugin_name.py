from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PluginName(str, Enum):
    """Specifies the plugin to use to create a replication slot. The default value is pglogical."""

    NO_PREFERENCE = "no-preference"
    TEST_DECODING = "test-decoding"
    PGLOGICAL = "pglogical"

    __str__ = str.__str__


PluginNameOrStr: TypeAlias = Annotated[PluginName | str, open_enum_validator(PluginName)]
