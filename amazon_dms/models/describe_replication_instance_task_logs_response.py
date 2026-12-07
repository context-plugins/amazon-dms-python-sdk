from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_instance_task_log import ReplicationInstanceTaskLog, ReplicationInstanceTaskLogDict


class DescribeReplicationInstanceTaskLogsResponse(SdkBaseModel):
    replication_instance_arn: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance."""

    replication_instance_task_logs: Optional[list[ReplicationInstanceTaskLog]] = Field(
        default=UNSET, alias="ReplicationInstanceTaskLogs"
    )
    """An array of replication task log metadata. Each member of the array contains the replication task name, ARN, and
    task log size (in bytes)."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeReplicationInstanceTaskLogsResponseDict(TypedDict):
    replication_instance_arn: NotRequired[str]
    replication_instance_task_logs: NotRequired[list[ReplicationInstanceTaskLogDict]]
    marker: NotRequired[str]
