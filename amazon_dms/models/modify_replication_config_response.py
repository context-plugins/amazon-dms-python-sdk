from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_config import ReplicationConfig, ReplicationConfigDict


class ModifyReplicationConfigResponse(SdkBaseModel):
    replication_config: Optional[ReplicationConfig] = Field(default=UNSET, alias="ReplicationConfig")


class ModifyReplicationConfigResponseDict(TypedDict):
    replication_config: NotRequired[ReplicationConfigDict]
