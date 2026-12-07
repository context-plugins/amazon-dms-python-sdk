from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationTableStatistics(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TABLE_STATISTICS = "AmazonDMSv20160101.DescribeReplicationTableStatistics"

    __str__ = str.__str__


XAmzTargetDescribeReplicationTableStatisticsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationTableStatistics | str,
    open_enum_validator(XAmzTargetDescribeReplicationTableStatistics),
]
