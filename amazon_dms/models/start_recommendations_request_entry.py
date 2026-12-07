from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .recommendation_settings import RecommendationSettings, RecommendationSettingsDict


class StartRecommendationsRequestEntry(SdkBaseModel):
    database_id: str = Field(alias="DatabaseId")
    """The identifier of the source database."""

    settings: RecommendationSettings = Field(alias="Settings")


class StartRecommendationsRequestEntryDict(TypedDict):
    database_id: str
    settings: RecommendationSettingsDict
