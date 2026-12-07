from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeFleetAdvisorSchemaObjectSummaryRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """If you specify any of the following filters, the output includes information for only those schema objects that
    meet the filter criteria: schema-id – The ID of the schema, for example d4610ac5-e323-4ad9-bc50-eaf7249dfe9d.
    Example: describe-fleet-advisor-schema-object-summary --filter Name="schema-id",Values="50"
    """

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """End of support notice: On May 20, 2026, Amazon Web Services will end support for Amazon Web Services DMS Fleet
    Advisor;. After May 20, 2026, you will no longer be able to access the Amazon Web Services DMS Fleet Advisor;
    console or Amazon Web Services DMS Fleet Advisor; resources. For more information, see Amazon Web Services DMS Fleet
    Advisor end of support. Sets the maximum number of records returned in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned by a previous response, there are more results available. The value of NextToken is a
    unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep
    all other arguments unchanged."""


class DescribeFleetAdvisorSchemaObjectSummaryRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
