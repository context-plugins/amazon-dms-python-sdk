from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopDataMigrationMessage(SdkBaseModel):
    data_migration_identifier: str = Field(alias="DataMigrationIdentifier")
    """The identifier (name or ARN) of the data migration to stop."""


class StopDataMigrationMessageDict(TypedDict):
    data_migration_identifier: str
