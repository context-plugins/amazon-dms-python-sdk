from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApi(str, Enum):
    AMAZON_DM_SV20160101_CANCEL_METADATA_MODEL_CREATION = "AmazonDMSv20160101.CancelMetadataModelCreation"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApi),
]
