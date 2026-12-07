from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_configuration import RdsConfiguration, RdsConfigurationDict
from .rds_requirements import RdsRequirements, RdsRequirementsDict


class RdsRecommendation(SdkBaseModel):
    requirements_to_target: Optional[RdsRequirements] = Field(default=UNSET, alias="RequirementsToTarget")
    target_configuration: Optional[RdsConfiguration] = Field(default=UNSET, alias="TargetConfiguration")


class RdsRecommendationDict(TypedDict):
    requirements_to_target: NotRequired[RdsRequirementsDict]
    target_configuration: NotRequired[RdsConfigurationDict]
