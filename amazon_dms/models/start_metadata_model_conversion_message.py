from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartMetadataModelConversionMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the metadata models to convert. For the selection rule format and examples, see
    Selection rules in DMS Schema Conversion. Usage: Accepts only source selection rules, where server-name in the
    object locator matches the source data provider. Supports explicit, include, and exclude rule actions."""


class StartMetadataModelConversionMessageDict(TypedDict):
    migration_project_identifier: str
    selection_rules: str
