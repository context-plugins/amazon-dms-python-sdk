from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyReplicationTask(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_REPLICATION_TASK = "AmazonDMSv20160101.ModifyReplicationTask"

    __str__ = str.__str__


XAmzTargetModifyReplicationTaskOrStr: TypeAlias = Annotated[
    XAmzTargetModifyReplicationTask | str, open_enum_validator(XAmzTargetModifyReplicationTask)
]
