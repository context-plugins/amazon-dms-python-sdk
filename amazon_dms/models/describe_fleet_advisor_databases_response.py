from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_response import DatabaseResponse, DatabaseResponseDict


class DescribeFleetAdvisorDatabasesResponse(SdkBaseModel):
    databases: Optional[list[DatabaseResponse]] = Field(default=UNSET, alias="Databases")
    """Provides descriptions of the Fleet Advisor collector databases, including the database's collector, ID, and
    name."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged."""


class DescribeFleetAdvisorDatabasesResponseDict(TypedDict):
    databases: NotRequired[list[DatabaseResponseDict]]
    next_token: NotRequired[str]
