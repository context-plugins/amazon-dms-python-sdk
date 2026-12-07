from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationInstances(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_INSTANCES = "AmazonDMSv20160101.DescribeReplicationInstances"

    __str__ = str.__str__


XAmzTargetDescribeReplicationInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationInstances | str, open_enum_validator(XAmzTargetDescribeReplicationInstances)
]
