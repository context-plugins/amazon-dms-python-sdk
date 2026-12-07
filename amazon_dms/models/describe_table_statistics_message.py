from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeTableStatisticsMessage(SdkBaseModel):
    replication_task_arn: str = Field(alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 500."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters applied to table statistics. Valid filter names: schema-name | table-name | table-state A combination of
    filters creates an AND condition where each record matches all specified filters."""


class DescribeTableStatisticsMessageDict(TypedDict):
    replication_task_arn: str
    max_records: NotRequired[int]
    marker: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
