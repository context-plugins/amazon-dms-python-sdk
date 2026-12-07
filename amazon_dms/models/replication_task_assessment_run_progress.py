from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationTaskAssessmentRunProgress(SdkBaseModel):
    individual_assessment_count: Optional[int] = Field(default=UNSET, alias="IndividualAssessmentCount")
    """The number of individual assessments that are specified to run."""

    individual_assessment_completed_count: Optional[int] = Field(
        default=UNSET, alias="IndividualAssessmentCompletedCount"
    )
    """The number of individual assessments that have completed, successfully or not."""


class ReplicationTaskAssessmentRunProgressDict(TypedDict):
    individual_assessment_count: NotRequired[int]
    individual_assessment_completed_count: NotRequired[int]
