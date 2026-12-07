from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFleetAdvisorDatabasesRequest(SdkBaseModel):
    database_ids: list[str] = Field(alias="DatabaseIds")
    """The IDs of the Fleet Advisor collector databases to delete."""


class DeleteFleetAdvisorDatabasesRequestDict(TypedDict):
    database_ids: list[str]
