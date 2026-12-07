from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRunFleetAdvisorLsaAnalysis(str, Enum):
    AMAZON_DM_SV20160101_RUN_FLEET_ADVISOR_LSA_ANALYSIS = "AmazonDMSv20160101.RunFleetAdvisorLsaAnalysis"

    __str__ = str.__str__


XAmzTargetRunFleetAdvisorLsaAnalysisOrStr: TypeAlias = Annotated[
    XAmzTargetRunFleetAdvisorLsaAnalysis | str, open_enum_validator(XAmzTargetRunFleetAdvisorLsaAnalysis)
]
