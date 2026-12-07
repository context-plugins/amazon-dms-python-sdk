from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeMigrationProjectsMessage(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters to apply to the migration projects. The following filter names are supported:
    migration-project-identifier – The migration project name or ARN. instance-profile-identifier – The instance profile
    name or ARN. data-provider-identifier – The source or target data provider name or ARN.
    source-data-provider-identifier – The source data provider name or ARN. target-data-provider-identifier – The target
    data provider name or ARN."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, DMS includes a pagination token in the response so that you can retrieve the remaining results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Specifies the unique pagination token that makes it possible to display the next page of results. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. If Marker is returned by a previous response, there are more results available. The value of Marker is a
    unique pagination token for each page. To retrieve the next page, make the call again using the returned token and
    keeping all other arguments unchanged."""


class DescribeMigrationProjectsMessageDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
