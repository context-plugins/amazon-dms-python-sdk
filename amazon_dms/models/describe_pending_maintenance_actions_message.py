from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribePendingMaintenanceActionsMessage(SdkBaseModel):
    replication_instance_arn: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of the replication instance."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 100."""


class DescribePendingMaintenanceActionsMessageDict(TypedDict):
    replication_instance_arn: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    marker: NotRequired[str]
    max_records: NotRequired[int]
