from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApi(str, Enum):
    AMAZON_DM_SV20160101_CREATE_INSTANCE_PROFILE = "AmazonDMSv20160101.CreateInstanceProfile"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApi),
]
