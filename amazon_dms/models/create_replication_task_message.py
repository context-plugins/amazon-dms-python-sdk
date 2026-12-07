from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.migration_type import MigrationTypeOrStr
from .tag_model import TagModel, TagModelDict


class CreateReplicationTaskMessage(SdkBaseModel):
    replication_task_identifier: str = Field(alias="ReplicationTaskIdentifier")
    """An identifier for the replication task. Constraints: Must contain 1-255 alphanumeric characters or hyphens. First
    character must be a letter. Cannot end with a hyphen or contain two consecutive hyphens."""

    source_endpoint_arn: str = Field(alias="SourceEndpointArn")
    """An Amazon Resource Name (ARN) that uniquely identifies the source endpoint."""

    target_endpoint_arn: str = Field(alias="TargetEndpointArn")
    """An Amazon Resource Name (ARN) that uniquely identifies the target endpoint."""

    replication_instance_arn: str = Field(alias="ReplicationInstanceArn")
    """The Amazon Resource Name (ARN) of a replication instance."""

    migration_type: MigrationTypeOrStr = Field(alias="MigrationType")
    """The migration type. Valid values: full-load | cdc | full-load-and-cdc"""

    table_mappings: str = Field(alias="TableMappings")
    """The table mappings for the task, in JSON format. For more information, see Using Table Mapping to Specify Task
    Settings in the Database Migration Service User Guide."""

    replication_task_settings: Optional[str] = Field(default=UNSET, alias="ReplicationTaskSettings")
    """Overall settings for the task, in JSON format. For more information, see Specifying Task Settings for Database
    Migration Service Tasks in the Database Migration Service User Guide."""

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

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the replication task."""

    task_data: Optional[str] = Field(default=UNSET, alias="TaskData")
    """Supplemental information that the task requires to migrate the data for certain source and target endpoints. For
    more information, see Specifying Supplemental Data for Task Settings in the Database Migration Service User
    Guide."""

    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """A friendly name for the resource identifier at the end of the EndpointArn response parameter that is returned in
    the created Endpoint object. The value for this parameter can have up to 31 characters. It can contain only ASCII
    letters, digits, and hyphen ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only
    begin with a letter, such as Example-App-ARN1. For example, this value might result in the EndpointArn value
    arn:aws:dms:eu-west-1:012345678901:rep:Example-App-ARN1. If you don't specify a ResourceIdentifier value, DMS
    generates a default identifier value"""


class CreateReplicationTaskMessageDict(TypedDict):
    replication_task_identifier: str
    source_endpoint_arn: str
    target_endpoint_arn: str
    replication_instance_arn: str
    migration_type: MigrationTypeOrStr
    table_mappings: str
    replication_task_settings: NotRequired[str]
    cdc_start_time: NotRequired[RFC3339DateTime]
    cdc_start_position: NotRequired[str]
    cdc_stop_position: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    task_data: NotRequired[str]
    resource_identifier: NotRequired[str]
