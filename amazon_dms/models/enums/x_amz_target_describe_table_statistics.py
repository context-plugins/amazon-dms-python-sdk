from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTableStatistics(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_TABLE_STATISTICS = "AmazonDMSv20160101.DescribeTableStatistics"

    __str__ = str.__str__


XAmzTargetDescribeTableStatisticsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTableStatistics | str, open_enum_validator(XAmzTargetDescribeTableStatistics)
]
