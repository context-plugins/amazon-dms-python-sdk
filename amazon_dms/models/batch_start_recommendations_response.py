from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_start_recommendations_error_entry import (
    BatchStartRecommendationsErrorEntry,
    BatchStartRecommendationsErrorEntryDict,
)


class BatchStartRecommendationsResponse(SdkBaseModel):
    error_entries: Optional[list[BatchStartRecommendationsErrorEntry]] = Field(default=UNSET, alias="ErrorEntries")
    """A list with error details about the analysis of each source database."""


class BatchStartRecommendationsResponseDict(TypedDict):
    error_entries: NotRequired[list[BatchStartRecommendationsErrorEntryDict]]
