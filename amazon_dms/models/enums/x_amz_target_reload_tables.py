from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetReloadTables(str, Enum):
    AMAZON_DM_SV20160101_RELOAD_TABLES = "AmazonDMSv20160101.ReloadTables"

    __str__ = str.__str__


XAmzTargetReloadTablesOrStr: TypeAlias = Annotated[
    XAmzTargetReloadTables | str, open_enum_validator(XAmzTargetReloadTables)
]
