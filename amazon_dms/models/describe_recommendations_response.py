from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation import Recommendation, RecommendationDict


class DescribeRecommendationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The unique pagination token returned for you to pass to a subsequent request. Fleet Advisor returns this token
    when the number of records in the response is greater than the MaxRecords value. To retrieve the next page, make the
    call again using the returned token and keeping all other arguments unchanged."""

    recommendations: Optional[list[Recommendation]] = Field(default=UNSET, alias="Recommendations")
    """The list of recommendations of target engines that Fleet Advisor created for the source database."""


class DescribeRecommendationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    recommendations: NotRequired[list[RecommendationDict]]
