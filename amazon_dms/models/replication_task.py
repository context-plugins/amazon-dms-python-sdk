from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.migration_type_replication_task import MigrationTypeReplicationTaskOrStr
from .replication_task_stats import ReplicationTaskStats, ReplicationTaskStatsDict


class ReplicationTask(SdkBaseModel):
    replication_task_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationTaskIdentifier")
    """The user-assigned replication task identifier or name. Constraints: Must contain 1-255 alphanumeric characters or
    hyphens. First character must be a letter. Cannot end with a hyphen or contain two consecutive hyphens."""

    source_endpoint_arn: Optional[str] = Field(default=UNSET, alias="SourceEndpointArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the endpoint."""

    target_endpoint_arn: Optional[str] = Field(default=UNSET, alias="TargetEndpointArn")
    """The ARN that uniquely identifies the endpoint."""

    replication_instance_arn: Optional[str] = Field(default=UNSET, alias="ReplicationInstanceArn")
    """The ARN of the replication instance."""

    migration_type: Optional[MigrationTypeReplicationTaskOrStr] = Field(default=UNSET, alias="MigrationType")
    """The type of migration."""

    table_mappings: Optional[str] = Field(default=UNSET, alias="TableMappings")
    """Table mappings specified in the task."""

    replication_task_settings: Optional[str] = Field(default=UNSET, alias="ReplicationTaskSettings")
    """The settings for the replication task."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the replication task. This response parameter can return one of the following values: "moving" –
    The task is being moved in response to running the MoveReplicationTask operation. "creating" – The task is being
    created in response to running the CreateReplicationTask operation. "deleting" – The task is being deleted in
    response to running the DeleteReplicationTask operation. "failed" – The task failed to successfully complete the
    database migration in response to running the StartReplicationTask operation. "failed-move" – The task failed to
    move in response to running the MoveRepl"""

    last_failure_message: Optional[str] = Field(default=UNSET, alias="LastFailureMessage")
    """The last error (failure) message generated for the replication task."""

    stop_reason: Optional[str] = Field(default=UNSET, alias="StopReason")
    """The reason the replication task was stopped. This response parameter can return one of the following values:
    "Stop Reason NORMAL" – The task completed successfully with no additional information returned. "Stop Reason
    RECOVERABLE_ERROR" "Stop Reason FATAL_ERROR" "Stop Reason FULL_LOAD_ONLY_FINISHED" – The task completed the full
    load phase. DMS applied cached changes if you set StopTaskCachedChangesApplied to true. "Stop Reason
    STOPPED_AFTER_FULL_LOAD" – Full load completed, with cached changes not applied "Stop Reason
    STOPPED_AFTER_CACHED_EVENTS" – Full load completed, with cached changes app"""

    replication_task_creation_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ReplicationTaskCreationDate"
    )
    """The date the replication task was created."""

    replication_task_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplicationTaskStartDate")
    """The date the replication task is scheduled to start."""

    cdc_start_position: Optional[str] = Field(default=UNSET, alias="CdcStartPosition")
    """Indicates when you want a change data capture (CDC) operation to start. Use either CdcStartPosition or
    CdcStartTime to specify when you want the CDC operation to start. Specifying both values results in an error. The
    value can be in date, checkpoint, or LSN/SCN format. Date Example: --cdc-start-position “2018-03-08T12:12:12”
    Checkpoint Example: --cdc-start-position
    "checkpoint:V1#27#mysql-bin-changelog.157832:1975:-1:2002:677883278264080:mysql-bin-changelog.157832:1876#0#0#*#0#93"
    LSN Example: --cdc-start-position “mysql-bin-changelog.000024:373”"""

    cdc_stop_position: Optional[str] = Field(default=UNSET, alias="CdcStopPosition")
    """Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or
    commit time. Server time example: --cdc-stop-position “server_time:2018-02-09T12:12:12” Commit time example:
    --cdc-stop-position “commit_time:2018-02-09T12:12:12“"""

    recovery_checkpoint: Optional[str] = Field(default=UNSET, alias="RecoveryCheckpoint")
    """Indicates the last checkpoint that occurred during a change data capture (CDC) operation. You can provide this
    value to the CdcStartPosition parameter to start a CDC operation that begins at that checkpoint."""

    replication_task_arn: Optional[str] = Field(default=UNSET, alias="ReplicationTaskArn")
    """The Amazon Resource Name (ARN) of the replication task."""

    replication_task_stats: Optional[ReplicationTaskStats] = Field(default=UNSET, alias="ReplicationTaskStats")
    task_data: Optional[str] = Field(default=UNSET, alias="TaskData")
    """Supplemental information that the task requires to migrate the data for certain source and target endpoints. For
    more information, see Specifying Supplemental Data for Task Settings in the Database Migration Service User
    Guide."""

    target_replication_instance_arn: Optional[str] = Field(default=UNSET, alias="TargetReplicationInstanceArn")
    """The ARN of the replication instance to which this task is moved in response to running the MoveReplicationTask
    operation. Otherwise, this response parameter isn't a member of the ReplicationTask object."""


class ReplicationTaskDict(TypedDict):
    replication_task_identifier: NotRequired[str]
    source_endpoint_arn: NotRequired[str]
    target_endpoint_arn: NotRequired[str]
    replication_instance_arn: NotRequired[str]
    migration_type: NotRequired[MigrationTypeReplicationTaskOrStr]
    table_mappings: NotRequired[str]
    replication_task_settings: NotRequired[str]
    status: NotRequired[str]
    last_failure_message: NotRequired[str]
    stop_reason: NotRequired[str]
    replication_task_creation_date: NotRequired[RFC3339DateTime]
    replication_task_start_date: NotRequired[RFC3339DateTime]
    cdc_start_position: NotRequired[str]
    cdc_stop_position: NotRequired[str]
    recovery_checkpoint: NotRequired[str]
    replication_task_arn: NotRequired[str]
    replication_task_stats: NotRequired[ReplicationTaskStatsDict]
    task_data: NotRequired[str]
    target_replication_instance_arn: NotRequired[str]
