from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDataMigrationMessage(SdkBaseModel):
    data_migration_identifier: str = Field(alias="DataMigrationIdentifier")
    """The identifier (name or ARN) of the data migration to delete."""


class DeleteDataMigrationMessageDict(TypedDict):
    data_migration_identifier: str
