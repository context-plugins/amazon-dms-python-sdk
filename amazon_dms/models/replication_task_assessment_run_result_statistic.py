from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationTaskAssessmentRunResultStatistic(SdkBaseModel):
    passed: Optional[int] = Field(default=UNSET, alias="Passed")
    """The number of individual assessments that successfully passed all checks in the assessment run."""

    failed: Optional[int] = Field(default=UNSET, alias="Failed")
    """The number of individual assessments that failed to meet the criteria defined in the assessment run."""

    error: Optional[int] = Field(default=UNSET, alias="Error")
    """The number of individual assessments that encountered a critical error and could not complete properly."""

    warning: Optional[int] = Field(default=UNSET, alias="Warning")
    """Indicates that the recent completed AssessmentRun triggered a warning."""

    cancelled: Optional[int] = Field(default=UNSET, alias="Cancelled")
    """The number of individual assessments that were cancelled during the assessment run."""

    skipped: Optional[int] = Field(default=UNSET, alias="Skipped")
    """The number of individual assessments that were skipped during the assessment run."""


class ReplicationTaskAssessmentRunResultStatisticDict(TypedDict):
    passed: NotRequired[int]
    failed: NotRequired[int]
    error: NotRequired[int]
    warning: NotRequired[int]
    cancelled: NotRequired[int]
    skipped: NotRequired[int]
