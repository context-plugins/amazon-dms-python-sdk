from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeMetadataModelConversionsMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters to apply to the metadata model conversion requests. The following filter names are supported:
    request-id – The request identifier. status – The request status. Valid values: RECEIVED, IN_PROGRESS, SUCCESS,
    FAILED, CANCELING, CANCELED."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Specifies the unique pagination token that makes it possible to display the next page of results. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. If Marker is returned by a previous response, there are more results available. The value of Marker is a
    unique pagination token for each page. To retrieve the next page, make the call again using the returned token and
    keeping all other arguments unchanged."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, DMS includes a pagination token in the response so that you can retrieve the remaining results."""


class DescribeMetadataModelConversionsMessageDict(TypedDict):
    migration_project_identifier: str
    filters: NotRequired[list[FilterDict]]
    marker: NotRequired[str]
    max_records: NotRequired[int]
