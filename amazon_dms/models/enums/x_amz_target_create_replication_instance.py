from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateReplicationInstance(str, Enum):
    AMAZON_DM_SV20160101_CREATE_REPLICATION_INSTANCE = "AmazonDMSv20160101.CreateReplicationInstance"

    __str__ = str.__str__


XAmzTargetCreateReplicationInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetCreateReplicationInstance | str, open_enum_validator(XAmzTargetCreateReplicationInstance)
]
