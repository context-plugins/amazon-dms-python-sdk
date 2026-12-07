from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reload_option_aws_database_migration_service_operations_api import (
    ReloadOptionAwsDatabaseMigrationServiceOperationsApiOrStr,
)
from .table_to_reload import TableToReload, TableToReloadDict


class ReloadReplicationTablesMessage(SdkBaseModel):
    replication_config_arn: str = Field(alias="ReplicationConfigArn")
    """The Amazon Resource Name of the replication config for which to reload tables."""

    tables_to_reload: list[TableToReload] = Field(alias="TablesToReload")
    """The list of tables to reload."""

    reload_option: Optional[ReloadOptionAwsDatabaseMigrationServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ReloadOption"
    )
    """Options for reload. Specify data-reload to reload the data and re-validate it if validation is enabled. Specify
    validate-only to re-validate the table. This option applies only when validation is enabled for the replication."""


class ReloadReplicationTablesMessageDict(TypedDict):
    replication_config_arn: str
    tables_to_reload: list[TableToReloadDict]
    reload_option: NotRequired[ReloadOptionAwsDatabaseMigrationServiceOperationsApiOrStr]
