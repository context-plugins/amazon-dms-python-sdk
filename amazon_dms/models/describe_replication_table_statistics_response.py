from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .table_statistics import TableStatistics, TableStatisticsDict


class DescribeReplicationTableStatisticsResponse(SdkBaseModel):
    replication_config_arn: Optional[str] = Field(default=UNSET, alias="ReplicationConfigArn")
    """The Amazon Resource Name of the replication config."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    replication_table_statistics: Optional[list[TableStatistics]] = Field(
        default=UNSET, alias="ReplicationTableStatistics"
    )
    """Returns table statistics on the replication, including table name, rows inserted, rows updated, and rows
    deleted."""


class DescribeReplicationTableStatisticsResponseDict(TypedDict):
    replication_config_arn: NotRequired[str]
    marker: NotRequired[str]
    replication_table_statistics: NotRequired[list[TableStatisticsDict]]
