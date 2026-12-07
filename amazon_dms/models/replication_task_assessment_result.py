from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ReplicationTaskAssessmentResult(SdkBaseModel):
    replication_task_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationTaskIdentifier")
    """The replication task identifier of the task on which the task assessment was run."""

    replication_task_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""

    replication_task_last_assessment_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ReplicationTaskLastAssessmentDate"
    )
    """The date the task assessment was completed."""

    assessment_status: Optional[str] = Field(default=UNSET, alias="AssessmentStatus")
    """The status of the task assessment."""

    assessment_results_file: Optional[str] = Field(default=UNSET, alias="AssessmentResultsFile")
    """The file containing the results of the task assessment."""

    assessment_results: Optional[str] = Field(default=UNSET, alias="AssessmentResults")
    """The task assessment results in JSON format. The response object only contains this field if you provide
    DescribeReplicationTaskAssessmentResultsMessage$ReplicationTaskArn in the request."""

    s3_object_url: Optional[str] = Field(default=UNSET, alias="S3ObjectUrl")
    """The URL of the S3 object containing the task assessment results. The response object only contains this field if
    you provide DescribeReplicationTaskAssessmentResultsMessage$ReplicationTaskArn in the request."""


class ReplicationTaskAssessmentResultDict(TypedDict):
    replication_task_identifier: NotRequired[str]
    replication_task_arn: NotRequired[str]
    replication_task_last_assessment_date: NotRequired[RFC3339DateTime]
    assessment_status: NotRequired[str]
    assessment_results_file: NotRequired[str]
    assessment_results: NotRequired[str]
    s3_object_url: NotRequired[str]
