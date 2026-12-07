from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_subnet_group import ReplicationSubnetGroup, ReplicationSubnetGroupDict


class ModifyReplicationSubnetGroupResponse(SdkBaseModel):
    replication_subnet_group: Optional[ReplicationSubnetGroup] = Field(default=UNSET, alias="ReplicationSubnetGroup")


class ModifyReplicationSubnetGroupResponseDict(TypedDict):
    replication_subnet_group: NotRequired[ReplicationSubnetGroupDict]
