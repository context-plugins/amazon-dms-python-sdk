from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.migration_type import MigrationTypeOrStr


class ModifyReplicationTaskMessage(SdkBaseModel):
    replication_task_arn: str = Field(alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""

    replication_task_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationTaskIdentifier")
    """The replication task identifier. Constraints: Must contain 1-255 alphanumeric characters or hyphens. First
    character must be a letter. Cannot end with a hyphen or contain two consecutive hyphens."""

    migration_type: Optional[MigrationTypeOrStr] = Field(default=UNSET, alias="MigrationType")
    """The migration type. Valid values: full-load | cdc | full-load-and-cdc"""

    table_mappings: Optional[str] = Field(default=UNSET, alias="TableMappings")
    """When using the CLI or boto3, provide the path of the JSON file that contains the table mappings. Precede the path
    with file://. For example, --table-mappings file://mappingfile.json. When working with the DMS API, provide the JSON
    as the parameter value."""

    replication_task_settings: Optional[str] = Field(default=UNSET, alias="ReplicationTaskSettings")
    """JSON file that contains settings for the task, such as task metadata settings."""

    cdc_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CdcStartTime")
    """Indicates the start time for a change data capture (CDC) operation. Use either CdcStartTime or CdcStartPosition
    to specify when you want a CDC operation to start. Specifying both values results in an error. Timestamp Example:
    --cdc-start-time “2018-03-08T12:12:12”"""

    cdc_start_position: Optional[str] = Field(default=UNSET, alias="CdcStartPosition")
    """Indicates when you want a change data capture (CDC) operation to start. Use either CdcStartPosition or
    CdcStartTime to specify when you want a CDC operation to start. Specifying both values results in an error. The
    value can be in date, checkpoint, or LSN/SCN format. Date Example: --cdc-start-position “2018-03-08T12:12:12”
    Checkpoint Example: --cdc-start-position
    "checkpoint:V1#27#mysql-bin-changelog.157832:1975:-1:2002:677883278264080:mysql-bin-changelog.157832:1876#0#0#*#0#93"
    LSN Example: --cdc-start-position “mysql-bin-changelog.000024:373” When you use this task setting with a source
    Post"""

    cdc_stop_position: Optional[str] = Field(default=UNSET, alias="CdcStopPosition")
    """Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or
    commit time. Server time example: --cdc-stop-position “server_time:2018-02-09T12:12:12” Commit time example:
    --cdc-stop-position “commit_time:2018-02-09T12:12:12“"""

    task_data: Optional[str] = Field(default=UNSET, alias="TaskData")
    """Supplemental information that the task requires to migrate the data for certain source and target endpoints. For
    more information, see Specifying Supplemental Data for Task Settings in the Database Migration Service User
    Guide."""


class ModifyReplicationTaskMessageDict(TypedDict):
    replication_task_arn: str
    replication_task_identifier: NotRequired[str]
    migration_type: NotRequired[MigrationTypeOrStr]
    table_mappings: NotRequired[str]
    replication_task_settings: NotRequired[str]
    cdc_start_time: NotRequired[RFC3339DateTime]
    cdc_start_position: NotRequired[str]
    cdc_stop_position: NotRequired[str]
    task_data: NotRequired[str]
