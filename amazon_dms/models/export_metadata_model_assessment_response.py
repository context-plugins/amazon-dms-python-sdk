from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_metadata_model_assessment_result_entry import (
    ExportMetadataModelAssessmentResultEntry,
    ExportMetadataModelAssessmentResultEntryDict,
)


class ExportMetadataModelAssessmentResponse(SdkBaseModel):
    pdf_report: Optional[ExportMetadataModelAssessmentResultEntry] = Field(default=UNSET, alias="PdfReport")
    csv_report: Optional[ExportMetadataModelAssessmentResultEntry] = Field(default=UNSET, alias="CsvReport")


class ExportMetadataModelAssessmentResponseDict(TypedDict):
    pdf_report: NotRequired[ExportMetadataModelAssessmentResultEntryDict]
    csv_report: NotRequired[ExportMetadataModelAssessmentResultEntryDict]
