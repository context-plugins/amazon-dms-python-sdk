from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyMigrationProject(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_MIGRATION_PROJECT = "AmazonDMSv20160101.ModifyMigrationProject"

    __str__ = str.__str__


XAmzTargetModifyMigrationProjectOrStr: TypeAlias = Annotated[
    XAmzTargetModifyMigrationProject | str, open_enum_validator(XAmzTargetModifyMigrationProject)
]
