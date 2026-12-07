from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_format import MessageFormatOrStr


class KinesisSettings(SdkBaseModel):
    stream_arn: Optional[str] = Field(default=UNSET, alias="StreamArn")
    """The Amazon Resource Name (ARN) for the Amazon Kinesis Data Streams endpoint."""

    message_format: Optional[MessageFormatOrStr] = Field(default=UNSET, alias="MessageFormat")
    """The output format for the records created on the endpoint. The message format is JSON (default) or
    JSON_UNFORMATTED (a single line with no tab)."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) for the IAM role that DMS uses to write to the Kinesis data stream. The role must
    allow the iam:PassRole action."""

    include_transaction_details: Optional[bool] = Field(default=UNSET, alias="IncludeTransactionDetails")
    """Provides detailed transaction information from the source database. This information includes a commit timestamp,
    a log position, and values for transaction_id, previous transaction_id, and transaction_record_id (the record offset
    within a transaction). The default is false."""

    include_partition_value: Optional[bool] = Field(default=UNSET, alias="IncludePartitionValue")
    """Shows the partition value within the Kinesis message output, unless the partition type is schema-table-type. The
    default is false."""

    partition_include_schema_table: Optional[bool] = Field(default=UNSET, alias="PartitionIncludeSchemaTable")
    """Prefixes schema and table names to partition values, when the partition type is primary-key-type. Doing this
    increases data distribution among Kinesis shards. For example, suppose that a SysBench schema has thousands of
    tables and each table has only limited range for a primary key. In this case, the same primary key is sent from
    thousands of tables to the same shard, which causes throttling. The default is false."""

    include_table_alter_operations: Optional[bool] = Field(default=UNSET, alias="IncludeTableAlterOperations")
    """Includes any data definition language (DDL) operations that change the table in the control data, such as
    rename-table, drop-table, add-column, drop-column, and rename-column. The default is false."""

    include_control_details: Optional[bool] = Field(default=UNSET, alias="IncludeControlDetails")
    """Shows detailed control information for table definition, column definition, and table and column changes in the
    Kinesis message output. The default is false."""

    include_null_and_empty: Optional[bool] = Field(default=UNSET, alias="IncludeNullAndEmpty")
    """Include NULL and empty columns for records migrated to the endpoint. The default is false."""

    no_hex_prefix: Optional[bool] = Field(default=UNSET, alias="NoHexPrefix")
    """Set this optional parameter to true to avoid adding a '0x' prefix to raw data in hexadecimal format. For example,
    by default, DMS adds a '0x' prefix to the LOB column type in hexadecimal format moving from an Oracle source to an
    Amazon Kinesis target. Use the NoHexPrefix endpoint setting to enable migration of RAW data type columns without
    adding the '0x' prefix."""

    use_large_integer_value: Optional[bool] = Field(default=UNSET, alias="UseLargeIntegerValue")
    """Specifies using the large integer value with Kinesis."""


class KinesisSettingsDict(TypedDict):
    stream_arn: NotRequired[str]
    message_format: NotRequired[MessageFormatOrStr]
    service_access_role_arn: NotRequired[str]
    include_transaction_details: NotRequired[bool]
    include_partition_value: NotRequired[bool]
    partition_include_schema_table: NotRequired[bool]
    include_table_alter_operations: NotRequired[bool]
    include_control_details: NotRequired[bool]
    include_null_and_empty: NotRequired[bool]
    no_hex_prefix: NotRequired[bool]
    use_large_integer_value: NotRequired[bool]
