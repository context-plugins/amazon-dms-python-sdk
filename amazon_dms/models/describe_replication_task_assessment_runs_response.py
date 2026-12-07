from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_task_assessment_run import ReplicationTaskAssessmentRun, ReplicationTaskAssessmentRunDict


class DescribeReplicationTaskAssessmentRunsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """A pagination token returned for you to pass to a subsequent request. If you pass this token as the Marker value
    in a subsequent request, the response includes only records beyond the marker, up to the value specified in the
    request by MaxRecords."""

    replication_task_assessment_runs: Optional[list[ReplicationTaskAssessmentRun]] = Field(
        default=UNSET, alias="ReplicationTaskAssessmentRuns"
    )
    """One or more premigration assessment runs as specified by Filters."""


class DescribeReplicationTaskAssessmentRunsResponseDict(TypedDict):
    marker: NotRequired[str]
    replication_task_assessment_runs: NotRequired[list[ReplicationTaskAssessmentRunDict]]
