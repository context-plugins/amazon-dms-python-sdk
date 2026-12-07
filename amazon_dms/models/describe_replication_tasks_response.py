from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_task import ReplicationTask, ReplicationTaskDict


class DescribeReplicationTasksResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    replication_tasks: Optional[list[ReplicationTask]] = Field(default=UNSET, alias="ReplicationTasks")
    """A description of the replication tasks."""


class DescribeReplicationTasksResponseDict(TypedDict):
    marker: NotRequired[str]
    replication_tasks: NotRequired[list[ReplicationTaskDict]]
