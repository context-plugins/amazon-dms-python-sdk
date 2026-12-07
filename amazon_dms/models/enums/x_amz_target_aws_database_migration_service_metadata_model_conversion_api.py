from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApi(str, Enum):
    AMAZON_DM_SV20160101_CANCEL_METADATA_MODEL_CONVERSION = "AmazonDMSv20160101.CancelMetadataModelConversion"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApi),
]
