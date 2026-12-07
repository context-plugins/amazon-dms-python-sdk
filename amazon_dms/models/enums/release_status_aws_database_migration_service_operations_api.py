from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReleaseStatusAwsDatabaseMigrationServiceOperationsApi(str, Enum):
    """The release status of the replication instance version."""

    BETA = "beta"
    PROD = "prod"

    __str__ = str.__str__


ReleaseStatusAwsDatabaseMigrationServiceOperationsApiOrStr: TypeAlias = Annotated[
    ReleaseStatusAwsDatabaseMigrationServiceOperationsApi | str,
    open_enum_validator(ReleaseStatusAwsDatabaseMigrationServiceOperationsApi),
]
