from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reload_option_reload_tables_message import ReloadOptionReloadTablesMessageOrStr
from .table_to_reload import TableToReload, TableToReloadDict


class ReloadTablesMessageAwsDatabaseMigrationServiceOperationsApi(SdkBaseModel):
    replication_task_arn: str = Field(alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""

    tables_to_reload: list[TableToReload] = Field(alias="TablesToReload")
    """The name and schema of the table to be reloaded."""

    reload_option: Optional[ReloadOptionReloadTablesMessageOrStr] = Field(default=UNSET, alias="ReloadOption")
    """Options for reload. Specify data-reload to reload the data and re-validate it if validation is enabled. Specify
    validate-only to re-validate the table. This option applies only when validation is enabled for the task. Valid
    values: data-reload, validate-only Default value is data-reload."""


class ReloadTablesMessageAwsDatabaseMigrationServiceOperationsApiDict(TypedDict):
    replication_task_arn: str
    tables_to_reload: list[TableToReloadDict]
    reload_option: NotRequired[ReloadOptionReloadTablesMessageOrStr]
