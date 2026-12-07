from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_migration_settings import DataMigrationSettings, DataMigrationSettingsDict
from .data_migration_statistics import DataMigrationStatistics, DataMigrationStatisticsDict
from .enums.data_migration_type_data_migration import DataMigrationTypeDataMigrationOrStr
from .source_data_setting import SourceDataSetting, SourceDataSettingDict
from .target_data_setting import TargetDataSetting, TargetDataSettingDict


class DataMigration(SdkBaseModel):
    data_migration_name: Optional[str] = Field(default=UNSET, alias="DataMigrationName")
    """The user-friendly name for the data migration."""

    data_migration_arn: Optional[str] = Field(default=UNSET, alias="DataMigrationArn")
    """The Amazon Resource Name (ARN) that identifies this replication."""

    data_migration_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DataMigrationCreateTime")
    """The UTC time when DMS created the data migration."""

    data_migration_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DataMigrationStartTime")
    """The UTC time when DMS started the data migration."""

    data_migration_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DataMigrationEndTime")
    """The UTC time when data migration ended."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The IAM role that the data migration uses to access Amazon Web Services resources."""

    migration_project_arn: Optional[str] = Field(default=UNSET, alias="MigrationProjectArn")
    """The Amazon Resource Name (ARN) of the data migration's associated migration project."""

    data_migration_type: Optional[DataMigrationTypeDataMigrationOrStr] = Field(default=UNSET, alias="DataMigrationType")
    """Specifies whether the data migration is full-load only, change data capture (CDC) only, or full-load and CDC."""

    data_migration_settings: Optional[DataMigrationSettings] = Field(default=UNSET, alias="DataMigrationSettings")
    source_data_settings: Optional[list[SourceDataSetting]] = Field(default=UNSET, alias="SourceDataSettings")
    """Specifies information about the data migration's source data provider."""

    target_data_settings: Optional[list[TargetDataSetting]] = Field(default=UNSET, alias="TargetDataSettings")
    """Specifies information about the data migration's target data provider."""

    data_migration_statistics: Optional[DataMigrationStatistics] = Field(default=UNSET, alias="DataMigrationStatistics")
    data_migration_status: Optional[str] = Field(default=UNSET, alias="DataMigrationStatus")
    """The current status of the data migration."""

    public_ip_addresses: Optional[list[str]] = Field(default=UNSET, alias="PublicIpAddresses")
    """The IP addresses of the endpoints for the data migration."""

    data_migration_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="DataMigrationCidrBlocks")
    """The CIDR blocks of the endpoints for the data migration."""

    last_failure_message: Optional[str] = Field(default=UNSET, alias="LastFailureMessage")
    """Information about the data migration's most recent error or failure."""

    stop_reason: Optional[str] = Field(default=UNSET, alias="StopReason")
    """The reason the data migration last stopped."""


class DataMigrationDict(TypedDict):
    data_migration_name: NotRequired[str]
    data_migration_arn: NotRequired[str]
    data_migration_create_time: NotRequired[RFC3339DateTime]
    data_migration_start_time: NotRequired[RFC3339DateTime]
    data_migration_end_time: NotRequired[RFC3339DateTime]
    service_access_role_arn: NotRequired[str]
    migration_project_arn: NotRequired[str]
    data_migration_type: NotRequired[DataMigrationTypeDataMigrationOrStr]
    data_migration_settings: NotRequired[DataMigrationSettingsDict]
    source_data_settings: NotRequired[list[SourceDataSettingDict]]
    target_data_settings: NotRequired[list[TargetDataSettingDict]]
    data_migration_statistics: NotRequired[DataMigrationStatisticsDict]
    data_migration_status: NotRequired[str]
    public_ip_addresses: NotRequired[list[str]]
    data_migration_cidr_blocks: NotRequired[list[str]]
    last_failure_message: NotRequired[str]
    stop_reason: NotRequired[str]
