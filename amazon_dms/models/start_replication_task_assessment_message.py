from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartReplicationTaskAssessmentMessage(SdkBaseModel):
    replication_task_arn: str = Field(alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""


class StartReplicationTaskAssessmentMessageDict(TypedDict):
    replication_task_arn: str
