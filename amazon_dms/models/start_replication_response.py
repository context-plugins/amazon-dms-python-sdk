from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication import Replication, ReplicationDict


class StartReplicationResponse(SdkBaseModel):
    replication: Optional[Replication] = Field(default=UNSET, alias="Replication")


class StartReplicationResponseDict(TypedDict):
    replication: NotRequired[ReplicationDict]
