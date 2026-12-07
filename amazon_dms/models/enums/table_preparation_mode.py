from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TablePreparationMode(str, Enum):
    """This setting determines how DMS handles the target tables before starting a data migration, either by leaving
    them untouched, dropping and recreating them, or truncating the existing data in the target tables."""

    DO_NOTHING = "do-nothing"
    TRUNCATE = "truncate"
    DROP_TABLES_ON_TARGET = "drop-tables-on-target"

    __str__ = str.__str__


TablePreparationModeOrStr: TypeAlias = Annotated[TablePreparationMode | str, open_enum_validator(TablePreparationMode)]
