from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMetadataModelCreation(str, Enum):
    AMAZON_DM_SV20160101_START_METADATA_MODEL_CREATION = "AmazonDMSv20160101.StartMetadataModelCreation"

    __str__ = str.__str__


XAmzTargetStartMetadataModelCreationOrStr: TypeAlias = Annotated[
    XAmzTargetStartMetadataModelCreation | str, open_enum_validator(XAmzTargetStartMetadataModelCreation)
]
