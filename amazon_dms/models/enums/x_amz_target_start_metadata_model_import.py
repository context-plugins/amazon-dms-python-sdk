from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMetadataModelImport(str, Enum):
    AMAZON_DM_SV20160101_START_METADATA_MODEL_IMPORT = "AmazonDMSv20160101.StartMetadataModelImport"

    __str__ = str.__str__


XAmzTargetStartMetadataModelImportOrStr: TypeAlias = Annotated[
    XAmzTargetStartMetadataModelImport | str, open_enum_validator(XAmzTargetStartMetadataModelImport)
]
