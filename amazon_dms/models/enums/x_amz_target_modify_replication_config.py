from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyReplicationConfig(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_REPLICATION_CONFIG = "AmazonDMSv20160101.ModifyReplicationConfig"

    __str__ = str.__str__


XAmzTargetModifyReplicationConfigOrStr: TypeAlias = Annotated[
    XAmzTargetModifyReplicationConfig | str, open_enum_validator(XAmzTargetModifyReplicationConfig)
]
