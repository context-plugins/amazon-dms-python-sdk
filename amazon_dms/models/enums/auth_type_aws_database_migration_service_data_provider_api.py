from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthTypeAwsDatabaseMigrationServiceDataProviderApi(str, Enum):
    """The authentication type for the database connection. Valid values are PASSWORD or NO."""

    NO = "no"
    PASSWORD = "password"

    __str__ = str.__str__


AuthTypeAwsDatabaseMigrationServiceDataProviderApiOrStr: TypeAlias = Annotated[
    AuthTypeAwsDatabaseMigrationServiceDataProviderApi | str,
    open_enum_validator(AuthTypeAwsDatabaseMigrationServiceDataProviderApi),
]
