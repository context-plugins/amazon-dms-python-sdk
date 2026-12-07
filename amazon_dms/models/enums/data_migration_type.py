from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataMigrationType(str, Enum):
    """Specifies if the data migration is full-load only, change data capture (CDC) only, or full-load and CDC."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


DataMigrationTypeOrStr: TypeAlias = Annotated[DataMigrationType | str, open_enum_validator(DataMigrationType)]
