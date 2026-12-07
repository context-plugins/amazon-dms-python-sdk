from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.replication_type import ReplicationTypeOrStr
from .premigration_assessment_status import PremigrationAssessmentStatus, PremigrationAssessmentStatusDict
from .provision_data import ProvisionData, ProvisionDataDict
from .replication_stats import ReplicationStats, ReplicationStatsDict


class Replication(SdkBaseModel):
    replication_config_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationConfigIdentifier")
    """The identifier for the ReplicationConfig associated with the replication."""

    replication_config_arn: Optional[str] = Field(default=UNSET, alias="ReplicationConfigArn")
    """The Amazon Resource Name for the ReplicationConfig associated with the replication."""

    source_endpoint_arn: Optional[str] = Field(default=UNSET, alias="SourceEndpointArn")
    """The Amazon Resource Name for an existing Endpoint the serverless replication uses for its data source."""

    target_endpoint_arn: Optional[str] = Field(default=UNSET, alias="TargetEndpointArn")
    """The Amazon Resource Name for an existing Endpoint the serverless replication uses for its data target."""

    replication_type: Optional[ReplicationTypeOrStr] = Field(default=UNSET, alias="ReplicationType")
    """The type of the serverless replication."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the serverless replication."""

    provision_data: Optional[ProvisionData] = Field(default=UNSET, alias="ProvisionData")
    premigration_assessment_statuses: Optional[list[PremigrationAssessmentStatus]] = Field(
        default=UNSET, alias="PremigrationAssessmentStatuses"
    )
    """The status output of premigration assessment in describe-replications."""

    stop_reason: Optional[str] = Field(default=UNSET, alias="StopReason")
    """The reason the replication task was stopped. This response parameter can return one of the following values:
    "Stop Reason NORMAL" "Stop Reason RECOVERABLE_ERROR" "Stop Reason FATAL_ERROR" "Stop Reason FULL_LOAD_ONLY_FINISHED"
    "Stop Reason STOPPED_AFTER_FULL_LOAD" – Full load completed, with cached changes not applied "Stop Reason
    STOPPED_AFTER_CACHED_EVENTS" – Full load completed, with cached changes applied "Stop Reason
    EXPRESS_LICENSE_LIMITS_REACHED" "Stop Reason STOPPED_AFTER_DDL_APPLY" – User-defined stop task after DDL applied
    "Stop Reason STOPPED_DUE_TO_LOW_MEMORY" "Stop Reason STOPPED_D"""

    failure_messages: Optional[list[str]] = Field(default=UNSET, alias="FailureMessages")
    """Error and other information about why a serverless replication failed."""

    replication_stats: Optional[ReplicationStats] = Field(default=UNSET, alias="ReplicationStats")
    start_replication_type: Optional[str] = Field(default=UNSET, alias="StartReplicationType")
    """The type of replication to start."""

    cdc_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CdcStartTime")
    """Indicates the start time for a change data capture (CDC) operation. Use either CdcStartTime or CdcStartPosition
    to specify when you want a CDC operation to start. Specifying both values results in an error."""

    cdc_start_position: Optional[str] = Field(default=UNSET, alias="CdcStartPosition")
    """Indicates the start time for a change data capture (CDC) operation. Use either CdcStartTime or CdcStartPosition
    to specify when you want a CDC operation to start. Specifying both values results in an error."""

    cdc_stop_position: Optional[str] = Field(default=UNSET, alias="CdcStopPosition")
    """Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or
    commit time."""

    recovery_checkpoint: Optional[str] = Field(default=UNSET, alias="RecoveryCheckpoint")
    """Indicates the last checkpoint that occurred during a change data capture (CDC) operation. You can provide this
    value to the CdcStartPosition parameter to start a CDC operation that begins at that checkpoint."""

    replication_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplicationCreateTime")
    """The time the serverless replication was created."""

    replication_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplicationUpdateTime")
    """The time the serverless replication was updated."""

    replication_last_stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplicationLastStopTime")
    """The timestamp when replication was last stopped."""

    replication_deprovision_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplicationDeprovisionTime")
    """The timestamp when DMS will deprovision the replication."""

    is_read_only: Optional[bool] = Field(default=UNSET, alias="IsReadOnly")
    """Indicates whether the serverless replication is read-only. When set to true, this replication is managed by DMS
    as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete
    read-only replications through their associated zero-ETL integration."""


class ReplicationDict(TypedDict):
    replication_config_identifier: NotRequired[str]
    replication_config_arn: NotRequired[str]
    source_endpoint_arn: NotRequired[str]
    target_endpoint_arn: NotRequired[str]
    replication_type: NotRequired[ReplicationTypeOrStr]
    status: NotRequired[str]
    provision_data: NotRequired[ProvisionDataDict]
    premigration_assessment_statuses: NotRequired[list[PremigrationAssessmentStatusDict]]
    stop_reason: NotRequired[str]
    failure_messages: NotRequired[list[str]]
    replication_stats: NotRequired[ReplicationStatsDict]
    start_replication_type: NotRequired[str]
    cdc_start_time: NotRequired[RFC3339DateTime]
    cdc_start_position: NotRequired[str]
    cdc_stop_position: NotRequired[str]
    recovery_checkpoint: NotRequired[str]
    replication_create_time: NotRequired[RFC3339DateTime]
    replication_update_time: NotRequired[RFC3339DateTime]
    replication_last_stop_time: NotRequired[RFC3339DateTime]
    replication_deprovision_time: NotRequired[RFC3339DateTime]
    is_read_only: NotRequired[bool]
