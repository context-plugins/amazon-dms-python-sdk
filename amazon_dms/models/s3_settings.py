from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.canned_acl_for_objects import CannedAclForObjectsOrStr
from .enums.compression_type import CompressionTypeOrStr
from .enums.data_format import DataFormatOrStr
from .enums.date_partition_delimiter import DatePartitionDelimiterOrStr
from .enums.date_partition_sequence import DatePartitionSequenceOrStr
from .enums.encoding_type import EncodingTypeOrStr
from .enums.encryption_mode import EncryptionModeOrStr
from .enums.parquet_version import ParquetVersionOrStr


class S3Settings(SdkBaseModel):
    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the iam:PassRole
    action. It is a required parameter that enables DMS to write and read objects from an S3 bucket."""

    external_table_definition: Optional[str] = Field(default=UNSET, alias="ExternalTableDefinition")
    """Specifies how tables are defined in the S3 source files only."""

    csv_row_delimiter: Optional[str] = Field(default=UNSET, alias="CsvRowDelimiter")
    r"""The delimiter used to separate rows in the .csv file for both source and target. The default is a carriage
    return (\n)."""

    csv_delimiter: Optional[str] = Field(default=UNSET, alias="CsvDelimiter")
    """The delimiter used to separate columns in the .csv file for both source and target. The default is a comma."""

    bucket_folder: Optional[str] = Field(default=UNSET, alias="BucketFolder")
    """An optional parameter to set a folder name in the S3 bucket. If provided, tables are created in the path
    bucketFolder/schema_name/table_name/. If this parameter isn't specified, then the path used is
    schema_name/table_name/."""

    bucket_name: Optional[str] = Field(default=UNSET, alias="BucketName")
    """The name of the S3 bucket."""

    compression_type: Optional[CompressionTypeOrStr] = Field(default=UNSET, alias="CompressionType")
    """An optional parameter to use GZIP to compress the target files. Set to GZIP to compress the target files. Either
    set this parameter to NONE (the default) or don't use it to leave the files uncompressed. This parameter applies to
    both .csv and .parquet file formats."""

    encryption_mode: Optional[EncryptionModeOrStr] = Field(default=UNSET, alias="EncryptionMode")
    """The type of server-side encryption that you want to use for your data. This encryption type is part of the
    endpoint settings or the extra connections attributes for Amazon S3. You can choose either SSE_S3 (the default) or
    SSE_KMS. For the ModifyEndpoint operation, you can change the existing value of the EncryptionMode parameter from
    SSE_KMS to SSE_S3. But you can’t change the existing value from SSE_S3 to SSE_KMS. To use SSE_S3, you need an
    Identity and Access Management (IAM) role with permission to allow "arn:aws:s3:::dms-*" to use the following
    actions: s3:CreateBucket s3:ListBucket s3:Del"""

    server_side_encryption_kms_key_id: Optional[str] = Field(default=UNSET, alias="ServerSideEncryptionKmsKeyId")
    """If you are using SSE_KMS for the EncryptionMode, provide the KMS key ID. The key that you use needs an attached
    policy that enables Identity and Access Management (IAM) user permissions and allows use of the key. Here is a CLI
    example: aws dms create-endpoint --endpoint-identifier value --endpoint-type target --engine-name s3 --s3-settings
    ServiceAccessRoleArn=value,BucketFolder=value,BucketName=value,EncryptionMode=SSE_KMS,ServerSideEncryptionKmsKeyId=value"""

    data_format: Optional[DataFormatOrStr] = Field(default=UNSET, alias="DataFormat")
    """The format of the data that you want to use for output. You can choose one of the following: csv : This is a
    row-based file format with comma-separated values (.csv). parquet : Apache Parquet (.parquet) is a columnar storage
    file format that features efficient compression and provides faster query response."""

    encoding_type: Optional[EncodingTypeOrStr] = Field(default=UNSET, alias="EncodingType")
    """The type of encoding you are using: RLE_DICTIONARY uses a combination of bit-packing and run-length encoding to
    store repeated values more efficiently. This is the default. PLAIN doesn't use encoding at all. Values are stored as
    they are. PLAIN_DICTIONARY builds a dictionary of the values encountered in a given column. The dictionary is stored
    in a dictionary page for each column chunk."""

    dict_page_size_limit: Optional[int] = Field(default=UNSET, alias="DictPageSizeLimit")
    """The maximum size of an encoded dictionary page of a column. If the dictionary page exceeds this, this column is
    stored using an encoding type of PLAIN. This parameter defaults to 1024 * 1024 bytes (1 MiB), the maximum size of a
    dictionary page before it reverts to PLAIN encoding. This size is used for .parquet file format only."""

    row_group_length: Optional[int] = Field(default=UNSET, alias="RowGroupLength")
    """The number of rows in a row group. A smaller row group size provides faster reads. But as the number of row
    groups grows, the slower writes become. This parameter defaults to 10,000 rows. This number is used for .parquet
    file format only. If you choose a value larger than the maximum, RowGroupLength is set to the max row group length
    in bytes (64 * 1024 * 1024)."""

    data_page_size: Optional[int] = Field(default=UNSET, alias="DataPageSize")
    """The size of one data page in bytes. This parameter defaults to 1024 * 1024 bytes (1 MiB). This number is used for
    .parquet file format only."""

    parquet_version: Optional[ParquetVersionOrStr] = Field(default=UNSET, alias="ParquetVersion")
    """The version of the Apache Parquet format that you want to use: parquet_1_0 (the default) or parquet_2_0."""

    enable_statistics: Optional[bool] = Field(default=UNSET, alias="EnableStatistics")
    """A value that enables statistics for Parquet pages and row groups. Choose true to enable statistics, false to
    disable. Statistics include NULL, DISTINCT, MAX, and MIN values. This parameter defaults to true. This value is used
    for .parquet file format only."""

    include_op_for_full_load: Optional[bool] = Field(default=UNSET, alias="IncludeOpForFullLoad")
    """A value that enables a full load to write INSERT operations to the comma-separated value (.csv) or .parquet
    output files only to indicate how the rows were added to the source database. DMS supports the IncludeOpForFullLoad
    parameter in versions 3.1.4 and later. DMS supports the use of the .parquet files with the IncludeOpForFullLoad
    parameter in versions 3.4.7 and later. For full load, records can only be inserted. By default (the false setting),
    no information is recorded in these output files for a full load to indicate that the rows were inserted at the
    source database. If IncludeOpForFull"""

    cdc_inserts_only: Optional[bool] = Field(default=UNSET, alias="CdcInsertsOnly")
    """A value that enables a change data capture (CDC) load to write only INSERT operations to .csv or columnar storage
    (.parquet) output files. By default (the false setting), the first field in a .csv or .parquet record contains the
    letter I (INSERT), U (UPDATE), or D (DELETE). These values indicate whether the row was inserted, updated, or
    deleted at the source database for a CDC load to the target. If CdcInsertsOnly is set to true or y, only INSERTs
    from the source database are migrated to the .csv or .parquet file. For .csv format only, how these INSERTs are
    recorded depends on the value of Inc"""

    timestamp_column_name: Optional[str] = Field(default=UNSET, alias="TimestampColumnName")
    """A value that when nonblank causes DMS to add a column with timestamp information to the endpoint data for an
    Amazon S3 target. DMS supports the TimestampColumnName parameter in versions 3.1.4 and later. DMS includes an
    additional STRING column in the .csv or .parquet object files of your migrated data when you set TimestampColumnName
    to a nonblank value. For a full load, each row of this timestamp column contains a timestamp for when the data was
    transferred from the source to the target by DMS. For a change data capture (CDC) load, each row of the timestamp
    column contains the timestamp for t"""

    parquet_timestamp_in_millisecond: Optional[bool] = Field(default=UNSET, alias="ParquetTimestampInMillisecond")
    """A value that specifies the precision of any TIMESTAMP column values that are written to an Amazon S3 object file
    in .parquet format. DMS supports the ParquetTimestampInMillisecond parameter in versions 3.1.4 and later. When
    ParquetTimestampInMillisecond is set to true or y, DMS writes all TIMESTAMP columns in a .parquet formatted file
    with millisecond precision. Otherwise, DMS writes them with microsecond precision. Currently, Amazon Athena and Glue
    can handle only millisecond precision for TIMESTAMP values. Set this parameter to true for S3 endpoint object files
    that are .parquet formatted on"""

    cdc_inserts_and_updates: Optional[bool] = Field(default=UNSET, alias="CdcInsertsAndUpdates")
    """A value that enables a change data capture (CDC) load to write INSERT and UPDATE operations to .csv or .parquet
    (columnar storage) output files. The default setting is false, but when CdcInsertsAndUpdates is set to true or y,
    only INSERTs and UPDATEs from the source database are migrated to the .csv or .parquet file. DMS supports the use of
    the .parquet files in versions 3.4.7 and later. How these INSERTs and UPDATEs are recorded depends on the value of
    the IncludeOpForFullLoad parameter. If IncludeOpForFullLoad is set to true, the first field of every CDC record is
    set to either I or U to ind"""

    date_partition_enabled: Optional[bool] = Field(default=UNSET, alias="DatePartitionEnabled")
    """When set to true, this parameter partitions S3 bucket folders based on transaction commit dates. The default
    value is false. For more information about date-based folder partitioning, see Using date-based folder
    partitioning."""

    date_partition_sequence: Optional[DatePartitionSequenceOrStr] = Field(default=UNSET, alias="DatePartitionSequence")
    """Identifies the sequence of the date format to use during folder partitioning. The default value is YYYYMMDD. Use
    this parameter when DatePartitionedEnabled is set to true."""

    date_partition_delimiter: Optional[DatePartitionDelimiterOrStr] = Field(
        default=UNSET, alias="DatePartitionDelimiter"
    )
    """Specifies a date separating delimiter to use during folder partitioning. The default value is SLASH. Use this
    parameter when DatePartitionedEnabled is set to true."""

    use_csv_no_sup_value: Optional[bool] = Field(default=UNSET, alias="UseCsvNoSupValue")
    """This setting applies if the S3 output files during a change data capture (CDC) load are written in .csv format.
    If set to true for columns not included in the supplemental log, DMS uses the value specified by CsvNoSupValue . If
    not set or set to false, DMS uses the null value for these columns. This setting is supported in DMS versions 3.4.1
    and later."""

    csv_no_sup_value: Optional[str] = Field(default=UNSET, alias="CsvNoSupValue")
    """This setting only applies if your Amazon S3 output files during a change data capture (CDC) load are written in
    .csv format. If UseCsvNoSupValue is set to true, specify a string value that you want DMS to use for all columns not
    included in the supplemental log. If you do not specify a string value, DMS uses the null value for these columns
    regardless of the UseCsvNoSupValue setting. This setting is supported in DMS versions 3.4.1 and later."""

    preserve_transactions: Optional[bool] = Field(default=UNSET, alias="PreserveTransactions")
    """If set to true, DMS saves the transaction order for a change data capture (CDC) load on the Amazon S3 target
    specified by CdcPath . For more information, see Capturing data changes (CDC) including transaction order on the S3
    target. This setting is supported in DMS versions 3.4.2 and later."""

    cdc_path: Optional[str] = Field(default=UNSET, alias="CdcPath")
    """Specifies the folder path of CDC files. For an S3 source, this setting is required if a task captures change
    data; otherwise, it's optional. If CdcPath is set, DMS reads CDC files from this path and replicates the data
    changes to the target endpoint. For an S3 target if you set PreserveTransactions to true, DMS verifies that you have
    set this parameter to a folder path on your S3 target where DMS can save the transaction order for the CDC load. DMS
    creates this CDC folder path in either your S3 target working directory or the S3 target location specified by
    BucketFolder and BucketName . For ex"""

    use_task_start_time_for_full_load_timestamp: Optional[bool] = Field(
        default=UNSET, alias="UseTaskStartTimeForFullLoadTimestamp"
    )
    """When set to true, this parameter uses the task start time as the timestamp column value instead of the time data
    is written to target. For full load, when useTaskStartTimeForFullLoadTimestamp is set to true, each row of the
    timestamp column contains the task start time. For CDC loads, each row of the timestamp column contains the
    transaction commit time. When useTaskStartTimeForFullLoadTimestamp is set to false, the full load timestamp in the
    timestamp column increments with the time data arrives at the target."""

    canned_acl_for_objects: Optional[CannedAclForObjectsOrStr] = Field(default=UNSET, alias="CannedAclForObjects")
    """A value that enables DMS to specify a predefined (canned) access control list for objects created in an Amazon S3
    bucket as .csv or .parquet files. For more information about Amazon S3 canned ACLs, see Canned ACL in the Amazon S3
    Developer Guide. The default value is NONE. Valid values include NONE, PRIVATE, PUBLIC_READ, PUBLIC_READ_WRITE,
    AUTHENTICATED_READ, AWS_EXEC_READ, BUCKET_OWNER_READ, and BUCKET_OWNER_FULL_CONTROL."""

    add_column_name: Optional[bool] = Field(default=UNSET, alias="AddColumnName")
    """An optional parameter that, when set to true or y, you can use to add column name information to the .csv output
    file. The default value is false. Valid values are true, false, y, and n."""

    cdc_max_batch_interval: Optional[int] = Field(default=UNSET, alias="CdcMaxBatchInterval")
    """Maximum length of the interval, defined in seconds, after which to output a file to Amazon S3. When
    CdcMaxBatchInterval and CdcMinFileSize are both specified, the file write is triggered by whichever parameter
    condition is met first within an DMS CloudFormation template. The default value is 60 seconds."""

    cdc_min_file_size: Optional[int] = Field(default=UNSET, alias="CdcMinFileSize")
    """Minimum file size, defined in kilobytes, to reach for a file output to Amazon S3. When CdcMinFileSize and
    CdcMaxBatchInterval are both specified, the file write is triggered by whichever parameter condition is met first
    within an DMS CloudFormation template. The default value is 32 MB."""

    csv_null_value: Optional[str] = Field(default=UNSET, alias="CsvNullValue")
    """An optional parameter that specifies how DMS treats null values. While handling the null value, you can use this
    parameter to pass a user-defined string as null when writing to the target. For example, when target columns are
    nullable, you can use this option to differentiate between the empty string value and the null value. So, if you set
    this parameter value to the empty string ("" or ''), DMS treats the empty string as the null value instead of NULL.
    The default value is NULL. Valid values include any valid string."""

    ignore_header_rows: Optional[int] = Field(default=UNSET, alias="IgnoreHeaderRows")
    """When this value is set to 1, DMS ignores the first row header in a .csv file. A value of 1 turns on the feature;
    a value of 0 turns off the feature. The default is 0."""

    max_file_size: Optional[int] = Field(default=UNSET, alias="MaxFileSize")
    """A value that specifies the maximum size (in KB) of any .csv file to be created while migrating to an S3 target
    during full load. The default value is 1,048,576 KB (1 GB). Valid values include 1 to 1,048,576."""

    rfc4180: Optional[bool] = Field(default=UNSET, alias="Rfc4180")
    """For an S3 source, when this value is set to true or y, each leading double quotation mark has to be followed by
    an ending double quotation mark. This formatting complies with RFC 4180. When this value is set to false or n,
    string literals are copied to the target as is. In this case, a delimiter (row or column) signals the end of the
    field. Thus, you can't use a delimiter as part of the string, because it signals the end of the value. For an S3
    target, an optional parameter used to set behavior to comply with RFC 4180 for data migrated to Amazon S3 using .csv
    file format only. When this value"""

    date_partition_timezone: Optional[str] = Field(default=UNSET, alias="DatePartitionTimezone")
    """When creating an S3 target endpoint, set DatePartitionTimezone to convert the current UTC time into a specified
    time zone. The conversion occurs when a date partition folder is created and a CDC filename is generated. The time
    zone format is Area/Location. Use this parameter when DatePartitionedEnabled is set to true, as shown in the
    following example: s3-settings='{"DatePartitionEnabled": true, "DatePartitionSequence": "YYYYMMDDHH",
    "DatePartitionDelimiter": "SLASH", "DatePartitionTimezone":"Asia/Seoul", "BucketName": "dms-nattarat-test"}'"""

    add_trailing_padding_character: Optional[bool] = Field(default=UNSET, alias="AddTrailingPaddingCharacter")
    """Use the S3 target endpoint setting AddTrailingPaddingCharacter to add padding on string data. The default value
    is false."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="ExpectedBucketOwner")
    """To specify a bucket owner and prevent sniping, you can use the ExpectedBucketOwner endpoint setting. Example:
    --s3-settings='{"ExpectedBucketOwner": "AWS_Account_ID"}' When you make a request to test a connection or perform a
    migration, S3 checks the account ID of the bucket owner against the specified parameter."""

    glue_catalog_generation: Optional[bool] = Field(default=UNSET, alias="GlueCatalogGeneration")
    """When true, allows Glue to catalog your S3 bucket. Creating an Glue catalog lets you use Athena to query your
    data."""


class S3SettingsDict(TypedDict):
    service_access_role_arn: NotRequired[str]
    external_table_definition: NotRequired[str]
    csv_row_delimiter: NotRequired[str]
    csv_delimiter: NotRequired[str]
    bucket_folder: NotRequired[str]
    bucket_name: NotRequired[str]
    compression_type: NotRequired[CompressionTypeOrStr]
    encryption_mode: NotRequired[EncryptionModeOrStr]
    server_side_encryption_kms_key_id: NotRequired[str]
    data_format: NotRequired[DataFormatOrStr]
    encoding_type: NotRequired[EncodingTypeOrStr]
    dict_page_size_limit: NotRequired[int]
    row_group_length: NotRequired[int]
    data_page_size: NotRequired[int]
    parquet_version: NotRequired[ParquetVersionOrStr]
    enable_statistics: NotRequired[bool]
    include_op_for_full_load: NotRequired[bool]
    cdc_inserts_only: NotRequired[bool]
    timestamp_column_name: NotRequired[str]
    parquet_timestamp_in_millisecond: NotRequired[bool]
    cdc_inserts_and_updates: NotRequired[bool]
    date_partition_enabled: NotRequired[bool]
    date_partition_sequence: NotRequired[DatePartitionSequenceOrStr]
    date_partition_delimiter: NotRequired[DatePartitionDelimiterOrStr]
    use_csv_no_sup_value: NotRequired[bool]
    csv_no_sup_value: NotRequired[str]
    preserve_transactions: NotRequired[bool]
    cdc_path: NotRequired[str]
    use_task_start_time_for_full_load_timestamp: NotRequired[bool]
    canned_acl_for_objects: NotRequired[CannedAclForObjectsOrStr]
    add_column_name: NotRequired[bool]
    cdc_max_batch_interval: NotRequired[int]
    cdc_min_file_size: NotRequired[int]
    csv_null_value: NotRequired[str]
    ignore_header_rows: NotRequired[int]
    max_file_size: NotRequired[int]
    rfc4180: NotRequired[bool]
    date_partition_timezone: NotRequired[str]
    add_trailing_padding_character: NotRequired[bool]
    expected_bucket_owner: NotRequired[str]
    glue_catalog_generation: NotRequired[bool]
