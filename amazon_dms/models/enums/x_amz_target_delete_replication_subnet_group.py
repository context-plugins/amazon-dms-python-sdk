from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteReplicationSubnetGroup(str, Enum):
    AMAZON_DM_SV20160101_DELETE_REPLICATION_SUBNET_GROUP = "AmazonDMSv20160101.DeleteReplicationSubnetGroup"

    __str__ = str.__str__


XAmzTargetDeleteReplicationSubnetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteReplicationSubnetGroup | str, open_enum_validator(XAmzTargetDeleteReplicationSubnetGroup)
]
