from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ReplicationTaskIndividualAssessment(SdkBaseModel):
    replication_task_individual_assessment_arn: Optional[str] = Field(
        default=UNSET, alias="ReplicationTaskIndividualAssessmentArn"
    )
    """Amazon Resource Name (ARN) of this individual assessment."""

    replication_task_assessment_run_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskAssessmentRunArn")
    """ARN of the premigration assessment run that is created to run this individual assessment."""

    individual_assessment_name: Optional[str] = Field(default=UNSET, alias="IndividualAssessmentName")
    """Name of this individual assessment."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Individual assessment status. This status can have one of the following values: "cancelled" "error" "failed"
    "passed" "pending" "skipped" "running"
    """

    replication_task_individual_assessment_start_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ReplicationTaskIndividualAssessmentStartDate"
    )
    """Date when this individual assessment was started as part of running the StartReplicationTaskAssessmentRun
    operation."""


class ReplicationTaskIndividualAssessmentDict(TypedDict):
    replication_task_individual_assessment_arn: NotRequired[str]
    replication_task_assessment_run_arn: NotRequired[str]
    individual_assessment_name: NotRequired[str]
    status: NotRequired[str]
    replication_task_individual_assessment_start_date: NotRequired[RFC3339DateTime]
