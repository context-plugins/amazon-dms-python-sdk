from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetMoveReplicationTask(str, Enum):
    AMAZON_DM_SV20160101_MOVE_REPLICATION_TASK = "AmazonDMSv20160101.MoveReplicationTask"

    __str__ = str.__str__


XAmzTargetMoveReplicationTaskOrStr: TypeAlias = Annotated[
    XAmzTargetMoveReplicationTask | str, open_enum_validator(XAmzTargetMoveReplicationTask)
]
