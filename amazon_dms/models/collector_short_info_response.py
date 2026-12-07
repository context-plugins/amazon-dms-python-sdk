from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollectorShortInfoResponse(SdkBaseModel):
    collector_referenced_id: Optional[str] = Field(default=UNSET, alias="CollectorReferencedId")
    """The reference ID of the Fleet Advisor collector."""

    collector_name: Optional[str] = Field(default=UNSET, alias="CollectorName")
    """The name of the Fleet Advisor collector."""


class CollectorShortInfoResponseDict(TypedDict):
    collector_referenced_id: NotRequired[str]
    collector_name: NotRequired[str]
