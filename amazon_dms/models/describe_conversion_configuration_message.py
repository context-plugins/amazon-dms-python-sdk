from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeConversionConfigurationMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The name or Amazon Resource Name (ARN) for the schema conversion project to describe."""


class DescribeConversionConfigurationMessageDict(TypedDict):
    migration_project_identifier: str
