from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .limitation import Limitation, LimitationDict


class DescribeRecommendationLimitationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The unique pagination token returned for you to pass to a subsequent request. Fleet Advisor returns this token
    when the number of records in the response is greater than the MaxRecords value. To retrieve the next page, make the
    call again using the returned token and keeping all other arguments unchanged."""

    limitations: Optional[list[Limitation]] = Field(default=UNSET, alias="Limitations")
    """The list of limitations for recommendations of target Amazon Web Services engines."""


class DescribeRecommendationLimitationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    limitations: NotRequired[list[LimitationDict]]
