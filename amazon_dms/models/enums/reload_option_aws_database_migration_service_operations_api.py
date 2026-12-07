from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReloadOptionAwsDatabaseMigrationServiceOperationsApi(str, Enum):
    """Options for reload. Specify data-reload to reload the data and re-validate it if validation is enabled. Specify
    validate-only to re-validate the table. This option applies only when validation is enabled for the replication."""

    DATA_RELOAD = "data-reload"
    VALIDATE_ONLY = "validate-only"

    __str__ = str.__str__


ReloadOptionAwsDatabaseMigrationServiceOperationsApiOrStr: TypeAlias = Annotated[
    ReloadOptionAwsDatabaseMigrationServiceOperationsApi | str,
    open_enum_validator(ReloadOptionAwsDatabaseMigrationServiceOperationsApi),
]
