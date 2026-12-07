from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceDataMigrationApi(str, Enum):
    AMAZON_DM_SV20160101_CREATE_DATA_MIGRATION = "AmazonDMSv20160101.CreateDataMigration"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceDataMigrationApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceDataMigrationApi),
]
