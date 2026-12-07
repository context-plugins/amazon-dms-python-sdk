from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyDataMigration(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_DATA_MIGRATION = "AmazonDMSv20160101.ModifyDataMigration"

    __str__ = str.__str__


XAmzTargetModifyDataMigrationOrStr: TypeAlias = Annotated[
    XAmzTargetModifyDataMigration | str, open_enum_validator(XAmzTargetModifyDataMigration)
]
