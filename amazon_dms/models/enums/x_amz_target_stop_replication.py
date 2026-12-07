from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopReplication(str, Enum):
    AMAZON_DM_SV20160101_STOP_REPLICATION = "AmazonDMSv20160101.StopReplication"

    __str__ = str.__str__


XAmzTargetStopReplicationOrStr: TypeAlias = Annotated[
    XAmzTargetStopReplication | str, open_enum_validator(XAmzTargetStopReplication)
]
