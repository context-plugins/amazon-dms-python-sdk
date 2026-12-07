from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationType(str, Enum):
    """The type of the serverless replication."""

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


ReplicationTypeOrStr: TypeAlias = Annotated[ReplicationType | str, open_enum_validator(ReplicationType)]
