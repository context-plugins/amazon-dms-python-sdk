from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceReplicationApi(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATIONS = "AmazonDMSv20160101.DescribeReplications"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceReplicationApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceReplicationApi),
]
