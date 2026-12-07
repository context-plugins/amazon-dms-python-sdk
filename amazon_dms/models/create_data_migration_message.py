from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_migration_type import DataMigrationTypeOrStr
from .source_data_setting import SourceDataSetting, SourceDataSettingDict
from .tag_model import TagModel, TagModelDict
from .target_data_setting import TargetDataSetting, TargetDataSettingDict


class CreateDataMigrationMessage(SdkBaseModel):
    data_migration_name: Optional[str] = Field(default=UNSET, alias="DataMigrationName")
    """A user-friendly name for the data migration. Data migration names have the following constraints: Must begin with
    a letter, and can only contain ASCII letters, digits, and hyphens. Can't end with a hyphen or contain two
    consecutive hyphens. Length must be from 1 to 255 characters."""

    migration_project_identifier: str = Field(alias="MigrationProjectIdentifier")
    """An identifier for the migration project."""

    data_migration_type: DataMigrationTypeOrStr = Field(alias="DataMigrationType")
    """Specifies if the data migration is full-load only, change data capture (CDC) only, or full-load and CDC."""

    service_access_role_arn: str = Field(alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) for the service access role that you want to use to create the data migration."""

    enable_cloudwatch_logs: Optional[bool] = Field(default=UNSET, alias="EnableCloudwatchLogs")
    """Specifies whether to enable CloudWatch logs for the data migration."""

    source_data_settings: Optional[list[SourceDataSetting]] = Field(default=UNSET, alias="SourceDataSettings")
    """Specifies information about the source data provider."""

    target_data_settings: Optional[list[TargetDataSetting]] = Field(default=UNSET, alias="TargetDataSettings")
    """Specifies information about the target data provider."""

    number_of_jobs: Optional[int] = Field(default=UNSET, alias="NumberOfJobs")
    """The number of parallel jobs that trigger parallel threads to unload the tables from the source, and then load
    them to the target."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the data migration."""

    selection_rules: Optional[str] = Field(default=UNSET, alias="SelectionRules")
    """An optional JSON string specifying what tables, views, and schemas to include or exclude from the migration."""


class CreateDataMigrationMessageDict(TypedDict):
    data_migration_name: NotRequired[str]
    migration_project_identifier: str
    data_migration_type: DataMigrationTypeOrStr
    service_access_role_arn: str
    enable_cloudwatch_logs: NotRequired[bool]
    source_data_settings: NotRequired[list[SourceDataSettingDict]]
    target_data_settings: NotRequired[list[TargetDataSettingDict]]
    number_of_jobs: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    selection_rules: NotRequired[str]
