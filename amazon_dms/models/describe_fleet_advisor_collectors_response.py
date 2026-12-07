from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collector_response import CollectorResponse, CollectorResponseDict


class DescribeFleetAdvisorCollectorsResponse(SdkBaseModel):
    collectors: Optional[list[CollectorResponse]] = Field(default=UNSET, alias="Collectors")
    """Provides descriptions of the Fleet Advisor collectors, including the collectors' name and ID, and the latest
    inventory data."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged."""


class DescribeFleetAdvisorCollectorsResponseDict(TypedDict):
    collectors: NotRequired[list[CollectorResponseDict]]
    next_token: NotRequired[str]
