from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_recommendations_request_entry import StartRecommendationsRequestEntry, StartRecommendationsRequestEntryDict


class BatchStartRecommendationsRequest(SdkBaseModel):
    data: Optional[list[StartRecommendationsRequestEntry]] = Field(default=UNSET, alias="Data")
    """Provides information about source databases to analyze. After this analysis, Fleet Advisor recommends target
    engines for each source database."""


class BatchStartRecommendationsRequestDict(TypedDict):
    data: NotRequired[list[StartRecommendationsRequestEntryDict]]
