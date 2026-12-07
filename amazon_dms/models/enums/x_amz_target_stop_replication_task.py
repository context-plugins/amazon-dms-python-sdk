from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopReplicationTask(str, Enum):
    AMAZON_DM_SV20160101_STOP_REPLICATION_TASK = "AmazonDMSv20160101.StopReplicationTask"

    __str__ = str.__str__


XAmzTargetStopReplicationTaskOrStr: TypeAlias = Annotated[
    XAmzTargetStopReplicationTask | str, open_enum_validator(XAmzTargetStopReplicationTask)
]
