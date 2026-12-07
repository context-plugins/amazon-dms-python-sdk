from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication import Replication, ReplicationDict


class StopReplicationResponse(SdkBaseModel):
    replication: Optional[Replication] = Field(default=UNSET, alias="Replication")


class StopReplicationResponseDict(TypedDict):
    replication: NotRequired[ReplicationDict]
