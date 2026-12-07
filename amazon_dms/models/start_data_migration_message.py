from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.start_type import StartTypeOrStr


class StartDataMigrationMessage(SdkBaseModel):
    data_migration_identifier: str = Field(alias="DataMigrationIdentifier")
    """The identifier (name or ARN) of the data migration to start."""

    start_type: StartTypeOrStr = Field(alias="StartType")
    """Specifies the start type for the data migration. Valid values include start-replication, reload-target, and
    resume-processing."""


class StartDataMigrationMessageDict(TypedDict):
    data_migration_identifier: str
    start_type: StartTypeOrStr
