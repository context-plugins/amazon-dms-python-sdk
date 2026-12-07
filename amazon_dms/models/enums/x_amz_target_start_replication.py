from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartReplication(str, Enum):
    AMAZON_DM_SV20160101_START_REPLICATION = "AmazonDMSv20160101.StartReplication"

    __str__ = str.__str__


XAmzTargetStartReplicationOrStr: TypeAlias = Annotated[
    XAmzTargetStartReplication | str, open_enum_validator(XAmzTargetStartReplication)
]
