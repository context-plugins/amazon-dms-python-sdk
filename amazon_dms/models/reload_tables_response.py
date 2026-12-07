from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReloadTablesResponse(SdkBaseModel):
    replication_task_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""


class ReloadTablesResponseDict(TypedDict):
    replication_task_arn: NotRequired[str]
