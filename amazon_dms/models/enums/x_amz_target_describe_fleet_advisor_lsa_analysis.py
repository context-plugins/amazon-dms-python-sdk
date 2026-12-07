from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetAdvisorLsaAnalysis(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_LSA_ANALYSIS = "AmazonDMSv20160101.DescribeFleetAdvisorLsaAnalysis"

    __str__ = str.__str__


XAmzTargetDescribeFleetAdvisorLsaAnalysisOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetAdvisorLsaAnalysis | str, open_enum_validator(XAmzTargetDescribeFleetAdvisorLsaAnalysis)
]
