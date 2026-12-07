from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataMigrationTypeDataMigration(str, Enum):
    """Specifies whether the data migration is full-load only, change data capture (CDC) only, or full-load and CDC."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


DataMigrationTypeDataMigrationOrStr: TypeAlias = Annotated[
    DataMigrationTypeDataMigration | str, open_enum_validator(DataMigrationTypeDataMigration)
]
