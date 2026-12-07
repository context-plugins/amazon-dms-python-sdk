from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteReplicationTaskAssessmentRunMessage(SdkBaseModel):
    replication_task_assessment_run_arn: str = Field(alias="ReplicationTaskAssessmentRunArn")
    """Amazon Resource Name (ARN) of the premigration assessment run to be deleted."""


class DeleteReplicationTaskAssessmentRunMessageDict(TypedDict):
    replication_task_assessment_run_arn: str
