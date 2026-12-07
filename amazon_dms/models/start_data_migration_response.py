from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_migration import DataMigration, DataMigrationDict


class StartDataMigrationResponse(SdkBaseModel):
    data_migration: Optional[DataMigration] = Field(default=UNSET, alias="DataMigration")


class StartDataMigrationResponseDict(TypedDict):
    data_migration: NotRequired[DataMigrationDict]
