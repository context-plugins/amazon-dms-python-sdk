from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MoveReplicationTaskMessage(SdkBaseModel):
    replication_task_arn: str = Field(alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the task that you want to move."""

    target_replication_instance_arn: str = Field(alias="TargetReplicationInstanceArn")
    """The ARN of the replication instance where you want to move the task to."""


class MoveReplicationTaskMessageDict(TypedDict):
    replication_task_arn: str
    target_replication_instance_arn: str
