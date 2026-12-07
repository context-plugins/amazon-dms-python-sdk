from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopDataMigration(str, Enum):
    AMAZON_DM_SV20160101_STOP_DATA_MIGRATION = "AmazonDMSv20160101.StopDataMigration"

    __str__ = str.__str__


XAmzTargetStopDataMigrationOrStr: TypeAlias = Annotated[
    XAmzTargetStopDataMigration | str, open_enum_validator(XAmzTargetStopDataMigration)
]
