from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExportMetadataModelAssessment(str, Enum):
    AMAZON_DM_SV20160101_EXPORT_METADATA_MODEL_ASSESSMENT = "AmazonDMSv20160101.ExportMetadataModelAssessment"

    __str__ = str.__str__


XAmzTargetExportMetadataModelAssessmentOrStr: TypeAlias = Annotated[
    XAmzTargetExportMetadataModelAssessment | str, open_enum_validator(XAmzTargetExportMetadataModelAssessment)
]
