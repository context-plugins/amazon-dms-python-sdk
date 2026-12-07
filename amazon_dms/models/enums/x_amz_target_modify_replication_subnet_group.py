from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyReplicationSubnetGroup(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_REPLICATION_SUBNET_GROUP = "AmazonDMSv20160101.ModifyReplicationSubnetGroup"

    __str__ = str.__str__


XAmzTargetModifyReplicationSubnetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetModifyReplicationSubnetGroup | str, open_enum_validator(XAmzTargetModifyReplicationSubnetGroup)
]
