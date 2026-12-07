from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .orderable_replication_instance import OrderableReplicationInstance, OrderableReplicationInstanceDict


class DescribeOrderableReplicationInstancesResponse(SdkBaseModel):
    orderable_replication_instances: Optional[list[OrderableReplicationInstance]] = Field(
        default=UNSET, alias="OrderableReplicationInstances"
    )
    """The order-able replication instances available."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeOrderableReplicationInstancesResponseDict(TypedDict):
    orderable_replication_instances: NotRequired[list[OrderableReplicationInstanceDict]]
    marker: NotRequired[str]
