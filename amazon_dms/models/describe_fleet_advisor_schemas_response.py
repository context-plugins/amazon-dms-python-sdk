from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_response import SchemaResponse, SchemaResponseDict


class DescribeFleetAdvisorSchemasResponse(SdkBaseModel):
    fleet_advisor_schemas: Optional[list[SchemaResponse]] = Field(default=UNSET, alias="FleetAdvisorSchemas")
    """A collection of SchemaResponse objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged."""


class DescribeFleetAdvisorSchemasResponseDict(TypedDict):
    fleet_advisor_schemas: NotRequired[list[SchemaResponseDict]]
    next_token: NotRequired[str]
