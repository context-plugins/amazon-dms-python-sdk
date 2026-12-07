from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_statistics import TableStatistics, TableStatisticsDict


class DescribeTableStatisticsResponse(SdkBaseModel):
    replication_task_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""

    table_statistics: Optional[list[TableStatistics]] = Field(default=UNSET, alias="TableStatistics")
    """The table statistics."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeTableStatisticsResponseDict(TypedDict):
    replication_task_arn: NotRequired[str]
    table_statistics: NotRequired[list[TableStatisticsDict]]
    marker: NotRequired[str]
