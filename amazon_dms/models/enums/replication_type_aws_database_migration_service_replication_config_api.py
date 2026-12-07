from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApi(str, Enum):
    """The type of DMS Serverless replication to provision using this replication configuration. Possible values:
    "full-load" "cdc" "full-load-and-cdc"
    """

    FULL_LOAD = "full-load"
    CDC = "cdc"
    FULL_LOAD_AND_CDC = "full-load-and-cdc"

    __str__ = str.__str__


ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApiOrStr: TypeAlias = Annotated[
    ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApi | str,
    open_enum_validator(ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApi),
]
