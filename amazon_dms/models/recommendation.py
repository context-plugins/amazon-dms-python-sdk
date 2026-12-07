from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation_data import RecommendationData, RecommendationDataDict
from .recommendation_settings import RecommendationSettings, RecommendationSettingsDict


class Recommendation(SdkBaseModel):
    database_id: Optional[str] = Field(default=UNSET, alias="DatabaseId")
    """The identifier of the source database for which Fleet Advisor provided this recommendation."""

    engine_name: Optional[str] = Field(default=UNSET, alias="EngineName")
    """The name of the target engine. Valid values include "rds-aurora-mysql", "rds-aurora-postgresql", "rds-mysql",
    "rds-oracle", "rds-sql-server", and "rds-postgresql"."""

    created_date: Optional[str] = Field(default=UNSET, alias="CreatedDate")
    """The date when Fleet Advisor created the target engine recommendation."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the target engine recommendation. Valid values include "alternate", "in-progress", "not-viable",
    and "recommended"."""

    preferred: Optional[bool] = Field(default=UNSET, alias="Preferred")
    """Indicates that this target is the rightsized migration destination."""

    settings: Optional[RecommendationSettings] = Field(default=UNSET, alias="Settings")
    data: Optional[RecommendationData] = Field(default=UNSET, alias="Data")


class RecommendationDict(TypedDict):
    database_id: NotRequired[str]
    engine_name: NotRequired[str]
    created_date: NotRequired[str]
    status: NotRequired[str]
    preferred: NotRequired[bool]
    settings: NotRequired[RecommendationSettingsDict]
    data: NotRequired[RecommendationDataDict]
