from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication import Replication, ReplicationDict


class DescribeReplicationsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    replications: Optional[list[Replication]] = Field(default=UNSET, alias="Replications")
    """The replication descriptions."""


class DescribeReplicationsResponseDict(TypedDict):
    marker: NotRequired[str]
    replications: NotRequired[list[ReplicationDict]]
