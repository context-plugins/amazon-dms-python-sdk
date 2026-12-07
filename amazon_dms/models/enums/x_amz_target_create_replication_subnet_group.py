from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateReplicationSubnetGroup(str, Enum):
    AMAZON_DM_SV20160101_CREATE_REPLICATION_SUBNET_GROUP = "AmazonDMSv20160101.CreateReplicationSubnetGroup"

    __str__ = str.__str__


XAmzTargetCreateReplicationSubnetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetCreateReplicationSubnetGroup | str, open_enum_validator(XAmzTargetCreateReplicationSubnetGroup)
]
