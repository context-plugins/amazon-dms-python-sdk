from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteMigrationProject(str, Enum):
    AMAZON_DM_SV20160101_DELETE_MIGRATION_PROJECT = "AmazonDMSv20160101.DeleteMigrationProject"

    __str__ = str.__str__


XAmzTargetDeleteMigrationProjectOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteMigrationProject | str, open_enum_validator(XAmzTargetDeleteMigrationProject)
]
