from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMetadataModelExportToTarget(str, Enum):
    AMAZON_DM_SV20160101_START_METADATA_MODEL_EXPORT_TO_TARGET = "AmazonDMSv20160101.StartMetadataModelExportToTarget"

    __str__ = str.__str__


XAmzTargetStartMetadataModelExportToTargetOrStr: TypeAlias = Annotated[
    XAmzTargetStartMetadataModelExportToTarget | str, open_enum_validator(XAmzTargetStartMetadataModelExportToTarget)
]
