from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartMetadataModelExportToTargetMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the metadata models to export to the target database. For the selection rule format
    and examples, see Selection rules in DMS Schema Conversion. Usage: Accepts only target selection rules, where
    server-name in the object locator matches the target data provider. Supports explicit, include, and exclude rule
    actions."""

    overwrite_extension_pack: Optional[bool] = Field(default=UNSET, alias="OverwriteExtensionPack")
    """Specifies whether to overwrite the extension pack if one already exists on the target database. The default value
    is true."""


class StartMetadataModelExportToTargetMessageDict(TypedDict):
    migration_project_identifier: str
    selection_rules: str
    overwrite_extension_pack: NotRequired[bool]
