from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceDataProviderApi(str, Enum):
    AMAZON_DM_SV20160101_CREATE_DATA_PROVIDER = "AmazonDMSv20160101.CreateDataProvider"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceDataProviderApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceDataProviderApi),
]
