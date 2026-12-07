from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationTypeReplicationConfig(str, Enum):
    """The type of the replication."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


ReplicationTypeReplicationConfigOrStr: TypeAlias = Annotated[
    ReplicationTypeReplicationConfig | str, open_enum_validator(ReplicationTypeReplicationConfig)
]
