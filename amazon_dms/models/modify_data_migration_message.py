from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_migration_type_modify_data_migration_message import DataMigrationTypeModifyDataMigrationMessageOrStr
from .source_data_setting import SourceDataSetting, SourceDataSettingDict
from .target_data_setting import TargetDataSetting, TargetDataSettingDict


class ModifyDataMigrationMessage(SdkBaseModel):
    data_migration_identifier: str = Field(alias="DataMigrationIdentifier")
    """The identifier (name or ARN) of the data migration to modify."""

    data_migration_name: Optional[str] = Field(default=UNSET, alias="DataMigrationName")
    """The new name for the data migration."""

    enable_cloudwatch_logs: Optional[bool] = Field(default=UNSET, alias="EnableCloudwatchLogs")
    """Whether to enable Cloudwatch logs for the data migration."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The new service access role ARN for the data migration."""

    data_migration_type: Optional[DataMigrationTypeModifyDataMigrationMessageOrStr] = Field(
        default=UNSET, alias="DataMigrationType"
    )
    """The new migration type for the data migration."""

    source_data_settings: Optional[list[SourceDataSetting]] = Field(default=UNSET, alias="SourceDataSettings")
    """The new information about the source data provider for the data migration."""

    target_data_settings: Optional[list[TargetDataSetting]] = Field(default=UNSET, alias="TargetDataSettings")
    """The new information about the target data provider for the data migration."""

    number_of_jobs: Optional[int] = Field(default=UNSET, alias="NumberOfJobs")
    """The number of parallel jobs that trigger parallel threads to unload the tables from the source, and then load
    them to the target."""

    selection_rules: Optional[str] = Field(default=UNSET, alias="SelectionRules")
    """A JSON-formatted string that defines what objects to include and exclude from the migration."""


class ModifyDataMigrationMessageDict(TypedDict):
    data_migration_identifier: str
    data_migration_name: NotRequired[str]
    enable_cloudwatch_logs: NotRequired[bool]
    service_access_role_arn: NotRequired[str]
    data_migration_type: NotRequired[DataMigrationTypeModifyDataMigrationMessageOrStr]
    source_data_settings: NotRequired[list[SourceDataSettingDict]]
    target_data_settings: NotRequired[list[TargetDataSettingDict]]
    number_of_jobs: NotRequired[int]
    selection_rules: NotRequired[str]
