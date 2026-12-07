from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteFleetAdvisorDatabasesResponse(SdkBaseModel):
    database_ids: Optional[list[str]] = Field(default=UNSET, alias="DatabaseIds")
    """The IDs of the databases that the operation deleted."""


class DeleteFleetAdvisorDatabasesResponseDict(TypedDict):
    database_ids: NotRequired[list[str]]
