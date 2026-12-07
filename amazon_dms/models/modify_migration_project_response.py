from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .migration_project import MigrationProject, MigrationProjectDict


class ModifyMigrationProjectResponse(SdkBaseModel):
    migration_project: Optional[MigrationProject] = Field(default=UNSET, alias="MigrationProject")


class ModifyMigrationProjectResponseDict(TypedDict):
    migration_project: NotRequired[MigrationProjectDict]
