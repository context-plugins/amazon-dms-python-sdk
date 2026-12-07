from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StartReplicationMessage(SdkBaseModel):
    replication_config_arn: str = Field(alias="ReplicationConfigArn")
    """The Amazon Resource Name of the replication for which to start replication."""

    start_replication_type: str = Field(alias="StartReplicationType")
    """The replication type. When the replication type is full-load or full-load-and-cdc, the only valid value for the
    first run of the replication is start-replication. This option will start the replication. You can also use
    ReloadTables to reload specific tables that failed during replication instead of restarting the replication. The
    resume-processing option isn't applicable for a full-load replication, because you can't resume partially loaded
    tables during the full load phase. For a full-load-and-cdc replication, DMS migrates table data, and then applies
    data changes that occur on the source. T"""

    premigration_assessment_settings: Optional[str] = Field(default=UNSET, alias="PremigrationAssessmentSettings")
    """User-defined settings for the premigration assessment. The possible values are: ResultLocationFolder: The folder
    within an Amazon S3 bucket where you want DMS to store the results of this assessment run. ResultEncryptionMode: The
    supported values are SSE_KMS and SSE_S3. If these values are not provided, then the files are not encrypted at rest.
    For more information, see Creating Amazon Web Services KMS keys to encrypt Amazon S3 target objects.
    ResultKmsKeyArn: The ARN of a customer KMS encryption key that you specify when you set ResultEncryptionMode to
    SSE_KMS. IncludeOnly: A space-separated"""

    cdc_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CdcStartTime")
    """Indicates the start time for a change data capture (CDC) operation. Use either CdcStartTime or CdcStartPosition
    to specify when you want a CDC operation to start. Specifying both values results in an error."""

    cdc_start_position: Optional[str] = Field(default=UNSET, alias="CdcStartPosition")
    """Indicates when you want a change data capture (CDC) operation to start. Use either CdcStartPosition or
    CdcStartTime to specify when you want a CDC operation to start. Specifying both values results in an error. The
    value can be in date, checkpoint, or LSN/SCN format."""

    cdc_stop_position: Optional[str] = Field(default=UNSET, alias="CdcStopPosition")
    """Indicates when you want a change data capture (CDC) operation to stop. The value can be either server time or
    commit time."""


class StartReplicationMessageDict(TypedDict):
    replication_config_arn: str
    start_replication_type: str
    premigration_assessment_settings: NotRequired[str]
    cdc_start_time: NotRequired[RFC3339DateTime]
    cdc_start_position: NotRequired[str]
    cdc_stop_position: NotRequired[str]
