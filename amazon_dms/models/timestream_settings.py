from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimestreamSettings(SdkBaseModel):
    database_name: str = Field(alias="DatabaseName")
    """Database name for the endpoint."""

    memory_duration: int = Field(alias="MemoryDuration")
    """Set this attribute to specify the length of time to store all of the tables in memory that are migrated into
    Amazon Timestream from the source database. Time is measured in units of hours. When Timestream data comes in, it
    first resides in memory for the specified duration, which allows quick access to it."""

    magnetic_duration: int = Field(alias="MagneticDuration")
    """Set this attribute to specify the default magnetic duration applied to the Amazon Timestream tables in days. This
    is the number of days that records remain in magnetic store before being discarded. For more information, see
    Storage in the Amazon Timestream Developer Guide."""

    cdc_inserts_and_updates: Optional[bool] = Field(default=UNSET, alias="CdcInsertsAndUpdates")
    """Set this attribute to true to specify that DMS only applies inserts and updates, and not deletes. Amazon
    Timestream does not allow deleting records, so if this value is false, DMS nulls out the corresponding record in the
    Timestream database rather than deleting it."""

    enable_magnetic_store_writes: Optional[bool] = Field(default=UNSET, alias="EnableMagneticStoreWrites")
    """Set this attribute to true to enable memory store writes. When this value is false, DMS does not write records
    that are older in days than the value specified in MagneticDuration, because Amazon Timestream does not allow memory
    writes by default. For more information, see Storage in the Amazon Timestream Developer Guide."""


class TimestreamSettingsDict(TypedDict):
    database_name: str
    memory_duration: int
    magnetic_duration: int
    cdc_inserts_and_updates: NotRequired[bool]
    enable_magnetic_store_writes: NotRequired[bool]
