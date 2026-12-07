from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_recommendation import RdsRecommendation, RdsRecommendationDict


class RecommendationData(SdkBaseModel):
    rds_engine: Optional[RdsRecommendation] = Field(default=UNSET, alias="RdsEngine")


class RecommendationDataDict(TypedDict):
    rds_engine: NotRequired[RdsRecommendationDict]
