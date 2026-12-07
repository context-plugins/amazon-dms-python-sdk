from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SourceDataSetting(SdkBaseModel):
    cdc_start_position: Optional[str] = Field(default=UNSET, alias="CDCStartPosition")
    """The change data capture (CDC) start position for the source data provider."""

    cdc_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CDCStartTime")
    """The change data capture (CDC) start time for the source data provider."""

    cdc_stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CDCStopTime")
    """The change data capture (CDC) stop time for the source data provider."""

    slot_name: Optional[str] = Field(default=UNSET, alias="SlotName")
    """The name of the replication slot on the source data provider. This attribute is only valid for a PostgreSQL or
    Aurora PostgreSQL source."""


class SourceDataSettingDict(TypedDict):
    cdc_start_position: NotRequired[str]
    cdc_start_time: NotRequired[RFC3339DateTime]
    cdc_stop_time: NotRequired[RFC3339DateTime]
    slot_name: NotRequired[str]
