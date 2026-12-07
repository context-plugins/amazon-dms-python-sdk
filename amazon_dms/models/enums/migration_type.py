from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MigrationType(str, Enum):
    """The migration type. Valid values: full-load | cdc | full-load-and-cdc"""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


MigrationTypeOrStr: TypeAlias = Annotated[MigrationType | str, open_enum_validator(MigrationType)]
