from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyReplicationInstance(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_REPLICATION_INSTANCE = "AmazonDMSv20160101.ModifyReplicationInstance"

    __str__ = str.__str__


XAmzTargetModifyReplicationInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetModifyReplicationInstance | str, open_enum_validator(XAmzTargetModifyReplicationInstance)
]
