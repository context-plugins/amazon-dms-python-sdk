from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApi(str, Enum):
    AMAZON_DM_SV20160101_CREATE_REPLICATION_CONFIG = "AmazonDMSv20160101.CreateReplicationConfig"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApi),
]
