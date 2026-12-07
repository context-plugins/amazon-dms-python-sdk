from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApi(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_ASSESSMENTS = "AmazonDMSv20160101.DescribeMetadataModelAssessments"

    __str__ = str.__str__


XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApi | str,
    open_enum_validator(XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApi),
]
