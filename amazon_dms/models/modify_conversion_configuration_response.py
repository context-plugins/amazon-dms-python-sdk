from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyConversionConfigurationResponse(SdkBaseModel):
    migration_project_identifier: Optional[str] = Field(default=UNSET, alias="MigrationProjectIdentifier")
    """The name or Amazon Resource Name (ARN) of the modified configuration."""


class ModifyConversionConfigurationResponseDict(TypedDict):
    migration_project_identifier: NotRequired[str]
