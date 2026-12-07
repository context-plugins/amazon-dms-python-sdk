from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteReplicationInstance(str, Enum):
    AMAZON_DM_SV20160101_DELETE_REPLICATION_INSTANCE = "AmazonDMSv20160101.DeleteReplicationInstance"

    __str__ = str.__str__


XAmzTargetDeleteReplicationInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteReplicationInstance | str, open_enum_validator(XAmzTargetDeleteReplicationInstance)
]
