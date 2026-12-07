from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_task_assessment_run import ReplicationTaskAssessmentRun, ReplicationTaskAssessmentRunDict


class DeleteReplicationTaskAssessmentRunResponse(SdkBaseModel):
    replication_task_assessment_run: Optional[ReplicationTaskAssessmentRun] = Field(
        default=UNSET, alias="ReplicationTaskAssessmentRun"
    )


class DeleteReplicationTaskAssessmentRunResponseDict(TypedDict):
    replication_task_assessment_run: NotRequired[ReplicationTaskAssessmentRunDict]
