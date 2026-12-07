from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationConfigs(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_CONFIGS = "AmazonDMSv20160101.DescribeReplicationConfigs"

    __str__ = str.__str__


XAmzTargetDescribeReplicationConfigsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationConfigs | str, open_enum_validator(XAmzTargetDescribeReplicationConfigs)
]
