from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicationTaskMessage(SdkBaseModel):
    replication_task_arn: str = Field(alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task to be deleted."""


class DeleteReplicationTaskMessageDict(TypedDict):
    replication_task_arn: str
