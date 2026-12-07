from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_task import ReplicationTask, ReplicationTaskDict


class ModifyReplicationTaskResponse(SdkBaseModel):
    replication_task: Optional[ReplicationTask] = Field(default=UNSET, alias="ReplicationTask")


class ModifyReplicationTaskResponseDict(TypedDict):
    replication_task: NotRequired[ReplicationTaskDict]
