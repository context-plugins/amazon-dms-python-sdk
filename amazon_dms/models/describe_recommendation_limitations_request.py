from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeRecommendationLimitationsRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters applied to the limitations described in the form of key-value pairs. Valid filter names: database-id |
    engine-name"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, Fleet Advisor includes a pagination token in the response so that you can retrieve the remaining results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies the unique pagination token that makes it possible to display the next page of results. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. If NextToken is returned by a previous response, there are more results available. The value of
    NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the
    next page. Keep all other arguments unchanged."""


class DescribeRecommendationLimitationsRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
