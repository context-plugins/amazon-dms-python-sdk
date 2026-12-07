from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_details import ErrorDetails, ErrorDetailsDict
from .export_sql_details import ExportSqlDetails, ExportSqlDetailsDict
from .progress import Progress, ProgressDict


class SchemaConversionRequest(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The schema conversion operation status. Possible values: RECEIVED – The operation is received but not yet queued
    for processing. IN_PROGRESS – The operation is queued or actively running. SUCCESS – The operation completed
    successfully. FAILED – The operation did not complete. CANCELING – The operation is being canceled. The operation
    might still succeed or fail before cancellation takes effect. CANCELED – The operation was canceled before
    completion."""

    request_identifier: Optional[str] = Field(default=UNSET, alias="RequestIdentifier")
    """The identifier for the schema conversion action."""

    migration_project_arn: Optional[str] = Field(default=UNSET, alias="MigrationProjectArn")
    """The migration project ARN."""

    error: Optional[ErrorDetails] = Field(default=UNSET, alias="Error")
    """Exactly one member is set."""

    export_sql_details: Optional[ExportSqlDetails] = Field(default=UNSET, alias="ExportSqlDetails")
    progress: Optional[Progress] = Field(default=UNSET, alias="Progress")


class SchemaConversionRequestDict(TypedDict):
    status: NotRequired[str]
    request_identifier: NotRequired[str]
    migration_project_arn: NotRequired[str]
    error: NotRequired[ErrorDetailsDict]
    export_sql_details: NotRequired[ExportSqlDetailsDict]
    progress: NotRequired[ProgressDict]
