from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_task_individual_assessment import (
    ReplicationTaskIndividualAssessment,
    ReplicationTaskIndividualAssessmentDict,
)


class DescribeReplicationTaskIndividualAssessmentsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """A pagination token returned for you to pass to a subsequent request. If you pass this token as the Marker value
    in a subsequent request, the response includes only records beyond the marker, up to the value specified in the
    request by MaxRecords."""

    replication_task_individual_assessments: Optional[list[ReplicationTaskIndividualAssessment]] = Field(
        default=UNSET, alias="ReplicationTaskIndividualAssessments"
    )
    """One or more individual assessments as specified by Filters."""


class DescribeReplicationTaskIndividualAssessmentsResponseDict(TypedDict):
    marker: NotRequired[str]
    replication_task_individual_assessments: NotRequired[list[ReplicationTaskIndividualAssessmentDict]]
