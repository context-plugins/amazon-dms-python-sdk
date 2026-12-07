from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicationSubnetGroupMessage(SdkBaseModel):
    replication_subnet_group_identifier: str = Field(alias="ReplicationSubnetGroupIdentifier")
    """The subnet group name of the replication instance."""


class DeleteReplicationSubnetGroupMessageDict(TypedDict):
    replication_subnet_group_identifier: str
