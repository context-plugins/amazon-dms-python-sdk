from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateReplicationSubnetGroupMessage(SdkBaseModel):
    replication_subnet_group_identifier: str = Field(alias="ReplicationSubnetGroupIdentifier")
    """The name for the replication subnet group. This value is stored as a lowercase string. Constraints: Must contain
    no more than 255 alphanumeric characters, periods, underscores, or hyphens. Must not be "default". Example:
    mySubnetgroup"""

    replication_subnet_group_description: str = Field(alias="ReplicationSubnetGroupDescription")
    """The description for the subnet group. Constraints: This parameter Must not contain non-printable control
    characters."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """Two or more subnet IDs to be assigned to the subnet group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the subnet group."""


class CreateReplicationSubnetGroupMessageDict(TypedDict):
    replication_subnet_group_identifier: str
    replication_subnet_group_description: str
    subnet_ids: list[str]
    tags: NotRequired[list[TagModelDict]]
