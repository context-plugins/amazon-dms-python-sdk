from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .metadata_model_properties import MetadataModelProperties, MetadataModelPropertiesDict


class StartMetadataModelCreationMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    selection_rules: str = Field(alias="SelectionRules")
    """A JSON string that identifies the source schema for the metadata model. For the selection rule format and
    examples, see Selection rules in DMS Schema Conversion. Usage: Accepts only source selection rules, where
    server-name in the object locator matches the source data provider. Supports only explicit rule actions. Exactly one
    rule is allowed."""

    metadata_model_name: str = Field(alias="MetadataModelName")
    """The name for the metadata model to use in subsequent operations."""

    properties: MetadataModelProperties = Field(alias="Properties")
    """Exactly one member is set."""


class StartMetadataModelCreationMessageDict(TypedDict):
    migration_project_identifier: str
    selection_rules: str
    metadata_model_name: str
    properties: MetadataModelPropertiesDict
