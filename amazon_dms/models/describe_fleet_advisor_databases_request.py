from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeFleetAdvisorDatabasesRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """If you specify any of the following filters, the output includes information for only those databases that meet
    the filter criteria: database-id – The ID of the database. database-name – The name of the database. database-engine
    – The name of the database engine. server-ip-address – The IP address of the database server. database-ip-address –
    The IP address of the database. collector-name – The name of the associated Fleet Advisor collector. An example is:
    describe-fleet-advisor-databases --filter Name="database-id",Values="45"
    """

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """Sets the maximum number of records returned in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned by a previous response, there are more results available. The value of NextToken is a
    unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep
    all other arguments unchanged."""


class DescribeFleetAdvisorDatabasesRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
