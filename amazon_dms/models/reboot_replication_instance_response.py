from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_instance import ReplicationInstance, ReplicationInstanceDict


class RebootReplicationInstanceResponse(SdkBaseModel):
    replication_instance: Optional[ReplicationInstance] = Field(default=UNSET, alias="ReplicationInstance")


class RebootReplicationInstanceResponseDict(TypedDict):
    replication_instance: NotRequired[ReplicationInstanceDict]
