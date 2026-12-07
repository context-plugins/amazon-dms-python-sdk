from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCollectorRequest(SdkBaseModel):
    collector_referenced_id: str = Field(alias="CollectorReferencedId")
    """The reference ID of the Fleet Advisor collector to delete."""


class DeleteCollectorRequestDict(TypedDict):
    collector_referenced_id: str
