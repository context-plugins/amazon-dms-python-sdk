from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.origin_start_metadata_model_import_message import OriginStartMetadataModelImportMessageOrStr


class StartMetadataModelImportMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the metadata models to import from the data provider. For the selection rule format
    and examples, see Selection rules in DMS Schema Conversion. Usage: Accepts source or target selection rules
    depending on the Origin parameter. The server-name in the object locator must match the corresponding data provider.
    Supports explicit, include, and exclude rule actions."""

    origin: OriginStartMetadataModelImportMessageOrStr = Field(alias="Origin")
    """Specifies the metadata tree to import into. You cannot import from a virtual target data provider."""

    refresh: Optional[bool] = Field(default=UNSET, alias="Refresh")
    """Specifies whether to refresh the selected metadata models from the data provider. When true, the import reloads
    the selected metadata models with current definitions and removes their existing subtree. When false (default), the
    import loads the full subtree that has not yet been loaded into the metadata tree."""


class StartMetadataModelImportMessageDict(TypedDict):
    migration_project_identifier: str
    selection_rules: str
    origin: OriginStartMetadataModelImportMessageOrStr
    refresh: NotRequired[bool]
