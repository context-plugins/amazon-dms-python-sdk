from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeFleetAdvisorSchemasRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """If you specify any of the following filters, the output includes information for only those schemas that meet the
    filter criteria: complexity – The schema's complexity, for example Simple. database-id – The ID of the schema's
    database. database-ip-address – The IP address of the schema's database. database-name – The name of the schema's
    database. database-engine – The name of the schema database's engine. original-schema-name – The name of the
    schema's database's main schema. schema-id – The ID of the schema, for example 15. schema-name – The name of the
    schema. server-ip-address – The IP add"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """Sets the maximum number of records returned in the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If NextToken is returned by a previous response, there are more results available. The value of NextToken is a
    unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep
    all other arguments unchanged."""


class DescribeFleetAdvisorSchemasRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
