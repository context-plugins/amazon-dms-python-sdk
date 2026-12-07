from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApi(str, Enum):
    AMAZON_DM_SV20160101_CREATE_MIGRATION_PROJECT = "AmazonDMSv20160101.CreateMigrationProject"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApi),
]
