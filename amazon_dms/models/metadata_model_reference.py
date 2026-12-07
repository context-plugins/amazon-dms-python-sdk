from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetadataModelReference(SdkBaseModel):
    metadata_model_name: Optional[str] = Field(default=UNSET, alias="MetadataModelName")
    """The name of the metadata model."""

    selection_rules: Optional[str] = Field(default=UNSET, alias="SelectionRules")
    """A JSON string that identifies this metadata model in the metadata tree. For the selection rule format, see
    Selection rules in DMS Schema Conversion. Usage: You can pass this value as the SelectionRules parameter to any
    operation that accepts selection rules, such as DescribeMetadataModel, StartMetadataModelConversion, and others."""


class MetadataModelReferenceDict(TypedDict):
    metadata_model_name: NotRequired[str]
    selection_rules: NotRequired[str]
