from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteMigrationProjectMessage(SdkBaseModel):
    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """The name or Amazon Resource Name (ARN) of the migration project to delete."""


class DeleteMigrationProjectMessageDict(TypedDict):
    migration_project_identifier: str
