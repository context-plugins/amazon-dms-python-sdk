from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartDataMigration(str, Enum):
    AMAZON_DM_SV20160101_START_DATA_MIGRATION = "AmazonDMSv20160101.StartDataMigration"

    __str__ = str.__str__


XAmzTargetStartDataMigrationOrStr: TypeAlias = Annotated[
    XAmzTargetStartDataMigration | str, open_enum_validator(XAmzTargetStartDataMigration)
]
