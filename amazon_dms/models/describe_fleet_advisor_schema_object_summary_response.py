from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_advisor_schema_object_response import FleetAdvisorSchemaObjectResponse, FleetAdvisorSchemaObjectResponseDict


class DescribeFleetAdvisorSchemaObjectSummaryResponse(SdkBaseModel):
    fleet_advisor_schema_objects: Optional[list[FleetAdvisorSchemaObjectResponse]] = Field(
        default=UNSET, alias="FleetAdvisorSchemaObjects"
    )
    """A collection of FleetAdvisorSchemaObjectResponse objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged."""


class DescribeFleetAdvisorSchemaObjectSummaryResponseDict(TypedDict):
    fleet_advisor_schema_objects: NotRequired[list[FleetAdvisorSchemaObjectResponseDict]]
    next_token: NotRequired[str]
