from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchStartRecommendationsErrorEntry(SdkBaseModel):
    database_id: Optional[str] = Field(default=UNSET, alias="DatabaseId")
    """The identifier of the source database."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The information about the error."""

    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The code of an error that occurred during the analysis of the source database."""


class BatchStartRecommendationsErrorEntryDict(TypedDict):
    database_id: NotRequired[str]
    message: NotRequired[str]
    code: NotRequired[str]
