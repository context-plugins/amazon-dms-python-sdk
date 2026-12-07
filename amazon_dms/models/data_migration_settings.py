from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataMigrationSettings(SdkBaseModel):
    number_of_jobs: Optional[int] = Field(default=UNSET, alias="NumberOfJobs")
    """The number of parallel jobs that trigger parallel threads to unload the tables from the source, and then load
    them to the target."""

    cloudwatch_logs_enabled: Optional[bool] = Field(default=UNSET, alias="CloudwatchLogsEnabled")
    """Whether to enable CloudWatch logging for the data migration."""

    selection_rules: Optional[str] = Field(default=UNSET, alias="SelectionRules")
    """A JSON-formatted string that defines what objects to include and exclude from the migration."""


class DataMigrationSettingsDict(TypedDict):
    number_of_jobs: NotRequired[int]
    cloudwatch_logs_enabled: NotRequired[bool]
    selection_rules: NotRequired[str]
