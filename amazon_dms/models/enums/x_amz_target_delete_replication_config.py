from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteReplicationConfig(str, Enum):
    AMAZON_DM_SV20160101_DELETE_REPLICATION_CONFIG = "AmazonDMSv20160101.DeleteReplicationConfig"

    __str__ = str.__str__


XAmzTargetDeleteReplicationConfigOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteReplicationConfig | str, open_enum_validator(XAmzTargetDeleteReplicationConfig)
]
