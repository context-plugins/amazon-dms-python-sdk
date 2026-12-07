from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecommendationSettings(SdkBaseModel):
    instance_sizing_type: str = Field(alias="InstanceSizingType")
    """The size of your target instance. Fleet Advisor calculates this value based on your data collection type, such as
    total capacity and resource utilization. Valid values include "total-capacity" and "utilization"."""

    workload_type: str = Field(alias="WorkloadType")
    """The deployment option for your target engine. For production databases, Fleet Advisor chooses Multi-AZ
    deployment. For development or test databases, Fleet Advisor chooses Single-AZ deployment. Valid values include
    "development" and "production"."""


class RecommendationSettingsDict(TypedDict):
    instance_sizing_type: str
    workload_type: str
