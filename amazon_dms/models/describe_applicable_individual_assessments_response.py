from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeApplicableIndividualAssessmentsResponse(SdkBaseModel):
    individual_assessment_names: Optional[list[str]] = Field(default=UNSET, alias="IndividualAssessmentNames")
    """List of names for the individual assessments supported by the premigration assessment run that you start based on
    the specified request parameters. For more information on the available individual assessments, including
    compatibility with different migration task configurations, see Working with premigration assessment runs in the
    Database Migration Service User Guide."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Pagination token returned for you to pass to a subsequent request. If you pass this token as the Marker value in
    a subsequent request, the response includes only records beyond the marker, up to the value specified in the request
    by MaxRecords."""


class DescribeApplicableIndividualAssessmentsResponseDict(TypedDict):
    individual_assessment_names: NotRequired[list[str]]
    marker: NotRequired[str]
