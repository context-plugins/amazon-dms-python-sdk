from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeApplicableIndividualAssessments(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_APPLICABLE_INDIVIDUAL_ASSESSMENTS = "AmazonDMSv20160101.DescribeApplicableIndividualAssessments"

    __str__ = str.__str__


XAmzTargetDescribeApplicableIndividualAssessmentsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeApplicableIndividualAssessments | str,
    open_enum_validator(XAmzTargetDescribeApplicableIndividualAssessments),
]
