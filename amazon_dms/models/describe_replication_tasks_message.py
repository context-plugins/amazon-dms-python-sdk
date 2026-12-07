from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeReplicationTasksMessage(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters applied to replication tasks. Valid filter names: replication-task-arn | replication-task-id |
    migration-type | endpoint-arn | replication-instance-arn"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    without_settings: Optional[bool] = Field(default=UNSET, alias="WithoutSettings")
    """An option to set to avoid returning information about settings. Use this to reduce overhead when setting
    information is too large. To use this option, choose true; otherwise, choose false (the default)."""


class DescribeReplicationTasksMessageDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
    without_settings: NotRequired[bool]
