from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TableStatistics(SdkBaseModel):
    schema_name: Optional[str] = Field(default=UNSET, alias="SchemaName")
    """The schema name."""

    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """The name of the table."""

    inserts: Optional[int] = Field(default=UNSET, alias="Inserts")
    """The number of insert actions performed on a table."""

    deletes: Optional[int] = Field(default=UNSET, alias="Deletes")
    """The number of delete actions performed on a table."""

    updates: Optional[int] = Field(default=UNSET, alias="Updates")
    """The number of update actions performed on a table."""

    ddls: Optional[int] = Field(default=UNSET, alias="Ddls")
    """The data definition language (DDL) used to build and modify the structure of your tables."""

    applied_inserts: Optional[int] = Field(default=UNSET, alias="AppliedInserts")
    """The number of insert actions applied on a target table."""

    applied_deletes: Optional[int] = Field(default=UNSET, alias="AppliedDeletes")
    """The number of delete actions applied on a target table."""

    applied_updates: Optional[int] = Field(default=UNSET, alias="AppliedUpdates")
    """The number of update actions applied on a target table."""

    applied_ddls: Optional[int] = Field(default=UNSET, alias="AppliedDdls")
    """The number of data definition language (DDL) statements used to build and modify the structure of your tables
    applied on the target."""

    full_load_rows: Optional[int] = Field(default=UNSET, alias="FullLoadRows")
    """The number of rows added during the full load operation."""

    full_load_condtnl_chk_failed_rows: Optional[int] = Field(default=UNSET, alias="FullLoadCondtnlChkFailedRows")
    """The number of rows that failed conditional checks during the full load operation (valid only for migrations where
    DynamoDB is the target)."""

    full_load_error_rows: Optional[int] = Field(default=UNSET, alias="FullLoadErrorRows")
    """The number of rows that failed to load during the full load operation (valid only for migrations where DynamoDB
    is the target)."""

    full_load_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FullLoadStartTime")
    """The time when the full load operation started."""

    full_load_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FullLoadEndTime")
    """The time when the full load operation completed."""

    full_load_reloaded: Optional[bool] = Field(default=UNSET, alias="FullLoadReloaded")
    """A value that indicates if the table was reloaded (true) or loaded as part of a new full load operation
    (false)."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The last time a table was updated."""

    table_state: Optional[str] = Field(default=UNSET, alias="TableState")
    """The state of the tables described. Valid states: Table does not exist | Before load | Full load | Table completed
    | Table cancelled | Table error | Table is being reloaded"""

    validation_pending_records: Optional[int] = Field(default=UNSET, alias="ValidationPendingRecords")
    """The number of records that have yet to be validated."""

    validation_failed_records: Optional[int] = Field(default=UNSET, alias="ValidationFailedRecords")
    """The number of records that failed validation."""

    validation_suspended_records: Optional[int] = Field(default=UNSET, alias="ValidationSuspendedRecords")
    """The number of records that couldn't be validated."""

    validation_state: Optional[str] = Field(default=UNSET, alias="ValidationState")
    """The validation state of the table. This parameter can have the following values: Not enabled – Validation isn't
    enabled for the table in the migration task. Pending records – Some records in the table are waiting for validation.
    Mismatched records – Some records in the table don't match between the source and target. Suspended records – Some
    records in the table couldn't be validated. No primary key –The table couldn't be validated because it has no
    primary key. Table error – The table wasn't validated because it's in an error state and some data wasn't migrated.
    Validated – All rows in the ta"""

    validation_state_details: Optional[str] = Field(default=UNSET, alias="ValidationStateDetails")
    """Additional details about the state of validation."""

    resync_state: Optional[str] = Field(default=UNSET, alias="ResyncState")
    """Records the current state of table resynchronization in the migration task. This parameter can have the following
    values: Not enabled – Resync is not enabled for the table in the migration task. Pending – The tables are waiting
    for resync. In progress – Resync in progress for some records in the table. No primary key – The table could not be
    resynced because it has no primary key. Last resync at: date/time – Resync session is finished at time. Time
    provided in UTC format."""

    resync_rows_attempted: Optional[int] = Field(default=UNSET, alias="ResyncRowsAttempted")
    """Records the total number of mismatched data rows where the system attempted to apply fixes in the target
    database."""

    resync_rows_succeeded: Optional[int] = Field(default=UNSET, alias="ResyncRowsSucceeded")
    """Records the total number of mismatched data rows where fixes were successfully applied in the target database."""

    resync_rows_failed: Optional[int] = Field(default=UNSET, alias="ResyncRowsFailed")
    """Records the total number of mismatched data rows where fix attempts failed in the target database."""

    resync_progress: Optional[float] = Field(default=UNSET, alias="ResyncProgress")
    """Calculates the percentage of failed validations that were successfully resynced to the system."""


class TableStatisticsDict(TypedDict):
    schema_name: NotRequired[str]
    table_name: NotRequired[str]
    inserts: NotRequired[int]
    deletes: NotRequired[int]
    updates: NotRequired[int]
    ddls: NotRequired[int]
    applied_inserts: NotRequired[int]
    applied_deletes: NotRequired[int]
    applied_updates: NotRequired[int]
    applied_ddls: NotRequired[int]
    full_load_rows: NotRequired[int]
    full_load_condtnl_chk_failed_rows: NotRequired[int]
    full_load_error_rows: NotRequired[int]
    full_load_start_time: NotRequired[RFC3339DateTime]
    full_load_end_time: NotRequired[RFC3339DateTime]
    full_load_reloaded: NotRequired[bool]
    last_update_time: NotRequired[RFC3339DateTime]
    table_state: NotRequired[str]
    validation_pending_records: NotRequired[int]
    validation_failed_records: NotRequired[int]
    validation_suspended_records: NotRequired[int]
    validation_state: NotRequired[str]
    validation_state_details: NotRequired[str]
    resync_state: NotRequired[str]
    resync_rows_attempted: NotRequired[int]
    resync_rows_succeeded: NotRequired[int]
    resync_rows_failed: NotRequired[int]
    resync_progress: NotRequired[float]
