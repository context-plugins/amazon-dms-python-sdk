from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDataMigration(str, Enum):
    AMAZON_DM_SV20160101_DELETE_DATA_MIGRATION = "AmazonDMSv20160101.DeleteDataMigration"

    __str__ = str.__str__


XAmzTargetDeleteDataMigrationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDataMigration | str, open_enum_validator(XAmzTargetDeleteDataMigration)
]
