from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.assessment_report_type import AssessmentReportTypeOrStr


class ExportMetadataModelAssessmentMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the metadata models to export a conversion assessment report for. For the selection
    rule format and examples, see Selection rules in DMS Schema Conversion. Usage: Accepts only source selection rules,
    where server-name in the object locator matches the source data provider. Supports only explicit rule actions."""

    file_name: Optional[str] = Field(default=UNSET, alias="FileName")
    """The name of the assessment file to create in your Amazon S3 bucket."""

    assessment_report_types: Optional[list[AssessmentReportTypeOrStr]] = Field(
        default=UNSET, alias="AssessmentReportTypes"
    )
    """The file format of the assessment file."""


class ExportMetadataModelAssessmentMessageDict(TypedDict):
    migration_project_identifier: str
    selection_rules: str
    file_name: NotRequired[str]
    assessment_report_types: NotRequired[list[AssessmentReportTypeOrStr]]
