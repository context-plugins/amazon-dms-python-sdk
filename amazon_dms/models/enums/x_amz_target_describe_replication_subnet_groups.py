from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationSubnetGroups(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_SUBNET_GROUPS = "AmazonDMSv20160101.DescribeReplicationSubnetGroups"

    __str__ = str.__str__


XAmzTargetDescribeReplicationSubnetGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationSubnetGroups | str, open_enum_validator(XAmzTargetDescribeReplicationSubnetGroups)
]
