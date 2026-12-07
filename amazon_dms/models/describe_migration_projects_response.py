from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .migration_project import MigrationProject, MigrationProjectDict


class DescribeMigrationProjectsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Specifies the unique pagination token that makes it possible to display the next page of results. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. If Marker is returned by a previous response, there are more results available. The value of Marker is a
    unique pagination token for each page. To retrieve the next page, make the call again using the returned token and
    keeping all other arguments unchanged."""

    migration_projects: Optional[list[MigrationProject]] = Field(default=UNSET, alias="MigrationProjects")
    """A description of migration projects."""


class DescribeMigrationProjectsResponseDict(TypedDict):
    marker: NotRequired[str]
    migration_projects: NotRequired[list[MigrationProjectDict]]
