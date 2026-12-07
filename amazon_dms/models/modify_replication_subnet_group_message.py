from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyReplicationSubnetGroupMessage(SdkBaseModel):
    replication_subnet_group_identifier: str = Field(alias="ReplicationSubnetGroupIdentifier")
    """The name of the replication instance subnet group."""

    replication_subnet_group_description: Optional[str] = Field(
        default=UNSET, alias="ReplicationSubnetGroupDescription"
    )
    """A description for the replication instance subnet group."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of subnet IDs."""


class ModifyReplicationSubnetGroupMessageDict(TypedDict):
    replication_subnet_group_identifier: str
    replication_subnet_group_description: NotRequired[str]
    subnet_ids: list[str]
