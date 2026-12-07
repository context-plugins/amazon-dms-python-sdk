from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteReplicationTask(str, Enum):
    AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK = "AmazonDMSv20160101.DeleteReplicationTask"

    __str__ = str.__str__


XAmzTargetDeleteReplicationTaskOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteReplicationTask | str, open_enum_validator(XAmzTargetDeleteReplicationTask)
]
