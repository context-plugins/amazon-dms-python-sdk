from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.origin_start_metadata_model_export_as_script_message import (
    OriginStartMetadataModelExportAsScriptMessageOrStr,
)


class StartMetadataModelExportAsScriptMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the metadata models to export as a SQL script. For the selection rule format and
    examples, see Selection rules in DMS Schema Conversion. Usage: Accepts source or target selection rules depending on
    the Origin parameter. The server-name in the object locator must match the corresponding data provider. Supports
    explicit, include, and exclude rule actions."""

    origin: OriginStartMetadataModelExportAsScriptMessageOrStr = Field(alias="Origin")
    """Specifies the metadata tree to export from."""

    file_name: Optional[str] = Field(default=UNSET, alias="FileName")
    """The name for the exported file. When you omit this parameter, the service generates a name from the data provider
    engine name and an export timestamp."""


class StartMetadataModelExportAsScriptMessageDict(TypedDict):
    migration_project_identifier: str
    selection_rules: str
    origin: OriginStartMetadataModelExportAsScriptMessageOrStr
    file_name: NotRequired[str]
