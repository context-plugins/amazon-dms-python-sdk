from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateReplicationTask(str, Enum):
    AMAZON_DM_SV20160101_CREATE_REPLICATION_TASK = "AmazonDMSv20160101.CreateReplicationTask"

    __str__ = str.__str__


XAmzTargetCreateReplicationTaskOrStr: TypeAlias = Annotated[
    XAmzTargetCreateReplicationTask | str, open_enum_validator(XAmzTargetCreateReplicationTask)
]
