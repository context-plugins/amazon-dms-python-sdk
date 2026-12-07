from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_migration import DataMigration, DataMigrationDict


class DescribeDataMigrationsResponse(SdkBaseModel):
    data_migrations: Optional[list[DataMigration]] = Field(default=UNSET, alias="DataMigrations")
    """Returns information about the data migrations used in the project."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeDataMigrationsResponseDict(TypedDict):
    data_migrations: NotRequired[list[DataMigrationDict]]
    marker: NotRequired[str]
