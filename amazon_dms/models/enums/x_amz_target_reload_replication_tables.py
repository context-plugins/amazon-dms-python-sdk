from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetReloadReplicationTables(str, Enum):
    AMAZON_DM_SV20160101_RELOAD_REPLICATION_TABLES = "AmazonDMSv20160101.ReloadReplicationTables"

    __str__ = str.__str__


XAmzTargetReloadReplicationTablesOrStr: TypeAlias = Annotated[
    XAmzTargetReloadReplicationTables | str, open_enum_validator(XAmzTargetReloadReplicationTables)
]
