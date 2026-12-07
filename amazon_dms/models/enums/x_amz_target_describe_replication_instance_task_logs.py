from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationInstanceTaskLogs(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCE_TASK_LOGS = "AmazonDMSv20160101.DescribeReplicationInstanceTaskLogs"

    __str__ = str.__str__


XAmzTargetDescribeReplicationInstanceTaskLogsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationInstanceTaskLogs | str,
    open_enum_validator(XAmzTargetDescribeReplicationInstanceTaskLogs),
]
