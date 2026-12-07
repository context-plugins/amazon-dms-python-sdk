from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataMigrationTypeModifyDataMigrationMessage(str, Enum):
    """The new migration type for the data migration."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


DataMigrationTypeModifyDataMigrationMessageOrStr: TypeAlias = Annotated[
    DataMigrationTypeModifyDataMigrationMessage | str, open_enum_validator(DataMigrationTypeModifyDataMigrationMessage)
]
