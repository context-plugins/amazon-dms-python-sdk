from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelMetadataModelConversionMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    request_identifier: str = Field(alias="RequestIdentifier")
    """The identifier for the metadata model conversion operation to cancel. This operation was initiated by
    StartMetadataModelConversion."""


class CancelMetadataModelConversionMessageDict(TypedDict):
    migration_project_identifier: str
    request_identifier: str
