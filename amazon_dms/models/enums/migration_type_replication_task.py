from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MigrationTypeReplicationTask(str, Enum):
    """The type of migration."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


MigrationTypeReplicationTaskOrStr: TypeAlias = Annotated[
    MigrationTypeReplicationTask | str, open_enum_validator(MigrationTypeReplicationTask)
]
