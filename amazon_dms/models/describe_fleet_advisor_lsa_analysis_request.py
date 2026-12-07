from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFleetAdvisorLsaAnalysisRequest(SdkBaseModel):
    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """Sets the maximum number of records returned in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned by a previous response, there are more results available. The value of NextToken is a
    unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep
    all other arguments unchanged."""


class DescribeFleetAdvisorLsaAnalysisRequestDict(TypedDict):
    max_records: NotRequired[int]
    next_token: NotRequired[str]
