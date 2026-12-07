from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMetadataModelConversion(str, Enum):
    AMAZON_DM_SV20160101_START_METADATA_MODEL_CONVERSION = "AmazonDMSv20160101.StartMetadataModelConversion"

    __str__ = str.__str__


XAmzTargetStartMetadataModelConversionOrStr: TypeAlias = Annotated[
    XAmzTargetStartMetadataModelConversion | str, open_enum_validator(XAmzTargetStartMetadataModelConversion)
]
