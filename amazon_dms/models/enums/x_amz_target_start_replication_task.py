from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartReplicationTask(str, Enum):
    AMAZON_DM_SV20160101_START_REPLICATION_TASK = "AmazonDMSv20160101.StartReplicationTask"

    __str__ = str.__str__


XAmzTargetStartReplicationTaskOrStr: TypeAlias = Annotated[
    XAmzTargetStartReplicationTask | str, open_enum_validator(XAmzTargetStartReplicationTask)
]
