from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthMechanismAwsDatabaseMigrationServiceDataProviderApi(str, Enum):
    """The authentication method for connecting to the data provider. Valid values are DEFAULT, MONGODB_CR, or
    SCRAM_SHA_1."""

    DEFAULT = "default"
    MONGODB_CR = "mongodb_cr"
    SCRAM_SHA_1 = "scram_sha_1"

    __str__ = str.__str__


AuthMechanismAwsDatabaseMigrationServiceDataProviderApiOrStr: TypeAlias = Annotated[
    AuthMechanismAwsDatabaseMigrationServiceDataProviderApi | str,
    open_enum_validator(AuthMechanismAwsDatabaseMigrationServiceDataProviderApi),
]
