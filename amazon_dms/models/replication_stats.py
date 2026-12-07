from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ReplicationStats(SdkBaseModel):
    full_load_progress_percent: Optional[int] = Field(default=UNSET, alias="FullLoadProgressPercent")
    """The percent complete for the full load serverless replication."""

    elapsed_time_millis: Optional[int] = Field(default=UNSET, alias="ElapsedTimeMillis")
    """The elapsed time of the replication, in milliseconds."""

    tables_loaded: Optional[int] = Field(default=UNSET, alias="TablesLoaded")
    """The number of tables loaded for this replication."""

    tables_loading: Optional[int] = Field(default=UNSET, alias="TablesLoading")
    """The number of tables currently loading for this replication."""

    tables_queued: Optional[int] = Field(default=UNSET, alias="TablesQueued")
    """The number of tables queued for this replication."""

    tables_errored: Optional[int] = Field(default=UNSET, alias="TablesErrored")
    """The number of errors that have occured for this replication."""

    fresh_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FreshStartDate")
    """The date the replication was started either with a fresh start or a target reload."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The date the replication is scheduled to start."""

    stop_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StopDate")
    """The date the replication was stopped."""

    full_load_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FullLoadStartDate")
    """The date the replication full load was started."""

    full_load_finish_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FullLoadFinishDate")
    """The date the replication full load was finished."""


class ReplicationStatsDict(TypedDict):
    full_load_progress_percent: NotRequired[int]
    elapsed_time_millis: NotRequired[int]
    tables_loaded: NotRequired[int]
    tables_loading: NotRequired[int]
    tables_queued: NotRequired[int]
    tables_errored: NotRequired[int]
    fresh_start_date: NotRequired[RFC3339DateTime]
    start_date: NotRequired[RFC3339DateTime]
    stop_date: NotRequired[RFC3339DateTime]
    full_load_start_date: NotRequired[RFC3339DateTime]
    full_load_finish_date: NotRequired[RFC3339DateTime]
