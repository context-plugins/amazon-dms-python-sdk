from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMetadataModelAssessment(str, Enum):
    AMAZON_DM_SV20160101_START_METADATA_MODEL_ASSESSMENT = "AmazonDMSv20160101.StartMetadataModelAssessment"

    __str__ = str.__str__


XAmzTargetStartMetadataModelAssessmentOrStr: TypeAlias = Annotated[
    XAmzTargetStartMetadataModelAssessment | str, open_enum_validator(XAmzTargetStartMetadataModelAssessment)
]
