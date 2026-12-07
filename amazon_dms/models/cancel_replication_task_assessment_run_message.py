from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelReplicationTaskAssessmentRunMessage(SdkBaseModel):
    replication_task_assessment_run_arn: str = Field(alias="ReplicationTaskAssessmentRunArn")
    """Amazon Resource Name (ARN) of the premigration assessment run to be canceled."""


class CancelReplicationTaskAssessmentRunMessageDict(TypedDict):
    replication_task_assessment_run_arn: str
