from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationInstanceTaskLog(SdkBaseModel):
    replication_task_name: Optional[str] = Field(default=UNSET, alias="ReplicationTaskName")
    """The name of the replication task."""

    replication_task_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""

    replication_instance_task_log_size: Optional[int] = Field(default=UNSET, alias="ReplicationInstanceTaskLogSize")
    """The size, in bytes, of the replication task log."""


class ReplicationInstanceTaskLogDict(TypedDict):
    replication_task_name: NotRequired[str]
    replication_task_arn: NotRequired[str]
    replication_instance_task_log_size: NotRequired[int]
