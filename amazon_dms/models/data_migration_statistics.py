from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataMigrationStatistics(SdkBaseModel):
    tables_loaded: Optional[int] = Field(default=UNSET, alias="TablesLoaded")
    """The number of tables loaded in the current data migration run."""

    elapsed_time_millis: Optional[int] = Field(default=UNSET, alias="ElapsedTimeMillis")
    """The elapsed duration of the data migration run."""

    tables_loading: Optional[int] = Field(default=UNSET, alias="TablesLoading")
    """The data migration's table loading progress."""

    full_load_percentage: Optional[int] = Field(default=UNSET, alias="FullLoadPercentage")
    """The data migration's progress in the full-load migration phase."""

    cdc_latency: Optional[int] = Field(default=UNSET, alias="CDCLatency")
    """The current latency of the change data capture (CDC) operation."""

    tables_queued: Optional[int] = Field(default=UNSET, alias="TablesQueued")
    """The number of tables that are waiting for processing."""

    tables_errored: Optional[int] = Field(default=UNSET, alias="TablesErrored")
    """The number of tables that DMS failed to process."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the migration started."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StopTime")
    """The time when the migration stopped or failed."""


class DataMigrationStatisticsDict(TypedDict):
    tables_loaded: NotRequired[int]
    elapsed_time_millis: NotRequired[int]
    tables_loading: NotRequired[int]
    full_load_percentage: NotRequired[int]
    cdc_latency: NotRequired[int]
    tables_queued: NotRequired[int]
    tables_errored: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
    stop_time: NotRequired[RFC3339DateTime]
