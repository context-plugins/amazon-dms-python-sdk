from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationTypeModifyReplicationConfigMessage(str, Enum):
    """The type of replication."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


ReplicationTypeModifyReplicationConfigMessageOrStr: TypeAlias = Annotated[
    ReplicationTypeModifyReplicationConfigMessage | str,
    open_enum_validator(ReplicationTypeModifyReplicationConfigMessage),
]
