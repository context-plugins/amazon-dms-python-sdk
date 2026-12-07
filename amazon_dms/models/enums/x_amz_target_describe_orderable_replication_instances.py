from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeOrderableReplicationInstances(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_ORDERABLE_REPLICATION_INSTANCES = "AmazonDMSv20160101.DescribeOrderableReplicationInstances"

    __str__ = str.__str__


XAmzTargetDescribeOrderableReplicationInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeOrderableReplicationInstances | str,
    open_enum_validator(XAmzTargetDescribeOrderableReplicationInstances),
]
