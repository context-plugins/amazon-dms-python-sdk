from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeConversionConfigurationResponse(SdkBaseModel):
    migration_project_identifier: Optional[str] = Field(default=UNSET, alias="MigrationProjectIdentifier")
    """The name or Amazon Resource Name (ARN) for the schema conversion project."""

    conversion_configuration: Optional[str] = Field(default=UNSET, alias="ConversionConfiguration")
    """A JSON string that contains the schema conversion settings for the migration project. For the format and
    available settings, see Specifying schema conversion settings for migration projects."""


class DescribeConversionConfigurationResponseDict(TypedDict):
    migration_project_identifier: NotRequired[str]
    conversion_configuration: NotRequired[str]
