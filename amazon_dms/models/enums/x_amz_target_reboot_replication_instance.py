from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRebootReplicationInstance(str, Enum):
    AMAZON_DM_SV20160101_REBOOT_REPLICATION_INSTANCE = "AmazonDMSv20160101.RebootReplicationInstance"

    __str__ = str.__str__


XAmzTargetRebootReplicationInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetRebootReplicationInstance | str, open_enum_validator(XAmzTargetRebootReplicationInstance)
]
