from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_task_assessment_result import ReplicationTaskAssessmentResult, ReplicationTaskAssessmentResultDict


class DescribeReplicationTaskAssessmentResultsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    bucket_name: Optional[str] = Field(default=UNSET, alias="BucketName")
    """- The Amazon S3 bucket where the task assessment report is located."""

    replication_task_assessment_results: Optional[list[ReplicationTaskAssessmentResult]] = Field(
        default=UNSET, alias="ReplicationTaskAssessmentResults"
    )
    """The task assessment report."""


class DescribeReplicationTaskAssessmentResultsResponseDict(TypedDict):
    marker: NotRequired[str]
    bucket_name: NotRequired[str]
    replication_task_assessment_results: NotRequired[list[ReplicationTaskAssessmentResultDict]]
