from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_subnet_group import ReplicationSubnetGroup, ReplicationSubnetGroupDict


class DescribeReplicationSubnetGroupsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    replication_subnet_groups: Optional[list[ReplicationSubnetGroup]] = Field(
        default=UNSET, alias="ReplicationSubnetGroups"
    )
    """A description of the replication subnet groups."""


class DescribeReplicationSubnetGroupsResponseDict(TypedDict):
    marker: NotRequired[str]
    replication_subnet_groups: NotRequired[list[ReplicationSubnetGroupDict]]
