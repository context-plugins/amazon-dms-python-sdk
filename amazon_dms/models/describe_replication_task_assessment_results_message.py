from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeReplicationTaskAssessmentResultsMessage(SdkBaseModel):
    replication_task_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the task. When this input parameter is specified,
    the API returns only one result and ignore the values of the MaxRecords and Marker parameters."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeReplicationTaskAssessmentResultsMessageDict(TypedDict):
    replication_task_arn: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
