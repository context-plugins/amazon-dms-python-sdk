from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeFleetAdvisorCollectorsRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """If you specify any of the following filters, the output includes information for only those collectors that meet
    the filter criteria: collector-referenced-id – The ID of the collector agent, for example
    d4610ac5-e323-4ad9-bc50-eaf7249dfe9d. collector-name – The name of the collector agent. An example is:
    describe-fleet-advisor-collectors --filter
    Name="collector-referenced-id",Values="d4610ac5-e323-4ad9-bc50-eaf7249dfe9d"
    """

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """Sets the maximum number of records returned in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned by a previous response, there are more results available. The value of NextToken is a
    unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep
    all other arguments unchanged."""


class DescribeFleetAdvisorCollectorsRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
