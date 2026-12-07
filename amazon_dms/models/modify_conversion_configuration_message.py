from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModifyConversionConfigurationMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The migration project name or Amazon Resource Name (ARN)."""

    conversion_configuration: str = Field(alias="ConversionConfiguration")
    """A JSON string that contains the schema conversion settings to update. For the format and available settings, see
    Specifying schema conversion settings for migration projects. Usage: Include only the sections and keys to change.
    The operation merges supplied values with the existing configuration."""


class ModifyConversionConfigurationMessageDict(TypedDict):
    migration_project_identifier: str
    conversion_configuration: str
