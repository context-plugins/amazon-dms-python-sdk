from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationTasks(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASKS = "AmazonDMSv20160101.DescribeReplicationTasks"

    __str__ = str.__str__


XAmzTargetDescribeReplicationTasksOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationTasks | str, open_enum_validator(XAmzTargetDescribeReplicationTasks)
]
