from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet import Subnet, SubnetDict


class ReplicationSubnetGroup(SdkBaseModel):
    replication_subnet_group_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationSubnetGroupIdentifier")
    """The identifier of the replication instance subnet group."""

    replication_subnet_group_description: Optional[str] = Field(
        default=UNSET, alias="ReplicationSubnetGroupDescription"
    )
    """A description for the replication subnet group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    subnet_group_status: Optional[str] = Field(default=UNSET, alias="SubnetGroupStatus")
    """The status of the subnet group."""

    subnets: Optional[list[Subnet]] = Field(default=UNSET, alias="Subnets")
    """The subnets that are in the subnet group."""

    supported_network_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedNetworkTypes")
    """The IP addressing protocol supported by the subnet group. This is used by a replication instance with values such
    as IPv4 only or Dual-stack that supports both IPv4 and IPv6 addressing. IPv6 only is not yet supported."""

    is_read_only: Optional[bool] = Field(default=UNSET, alias="IsReadOnly")
    """Indicates whether the replication subnet group is read-only. When set to true, this subnet group is managed by
    DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete
    read-only subnet groups through their associated zero-ETL integration."""


class ReplicationSubnetGroupDict(TypedDict):
    replication_subnet_group_identifier: NotRequired[str]
    replication_subnet_group_description: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_group_status: NotRequired[str]
    subnets: NotRequired[list[SubnetDict]]
    supported_network_types: NotRequired[list[str]]
    is_read_only: NotRequired[bool]
