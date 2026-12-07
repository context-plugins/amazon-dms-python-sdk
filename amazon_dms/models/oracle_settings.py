from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_method_oracle_settings import AuthenticationMethodOracleSettingsOrStr
from .enums.char_length_semantics import CharLengthSemanticsOrStr


class OracleSettings(SdkBaseModel):
    add_supplemental_logging: Optional[bool] = Field(default=UNSET, alias="AddSupplementalLogging")
    """Set this attribute to set up table-level supplemental logging for the Oracle database. This attribute enables
    PRIMARY KEY supplemental logging on all tables selected for a migration task. If you use this option, you still need
    to enable database-level supplemental logging."""

    archived_log_dest_id: Optional[int] = Field(default=UNSET, alias="ArchivedLogDestId")
    """Specifies the ID of the destination for the archived redo logs. This value should be the same as a number in the
    dest_id column of the v$archived_log view. If you work with an additional redo log destination, use the
    AdditionalArchivedLogDestId option to specify the additional destination ID. Doing this improves performance by
    ensuring that the correct logs are accessed from the outset."""

    additional_archived_log_dest_id: Optional[int] = Field(default=UNSET, alias="AdditionalArchivedLogDestId")
    """Set this attribute with ArchivedLogDestId in a primary/ standby setup. This attribute is useful in the case of a
    switchover. In this case, DMS needs to know which destination to get archive redo logs from to read changes. This
    need arises because the previous primary instance is now a standby instance after switchover. Although DMS supports
    the use of the Oracle RESETLOGS option to open the database, never use RESETLOGS unless necessary. For additional
    information about RESETLOGS, see RMAN Data Repair Concepts in the Oracle Database Backup and Recovery User's
    Guide."""

    extra_archived_log_dest_ids: Optional[list[int]] = Field(default=UNSET, alias="ExtraArchivedLogDestIds")
    """Specifies the IDs of one more destinations for one or more archived redo logs. These IDs are the values of the
    dest_id column in the v$archived_log view. Use this setting with the archivedLogDestId extra connection attribute in
    a primary-to-single setup or a primary-to-multiple-standby setup. This setting is useful in a switchover when you
    use an Oracle Data Guard database as a source. In this case, DMS needs information about what destination to get
    archive redo logs from to read changes. DMS needs this because after the switchover the previous primary is a
    standby instance. For example, in a"""

    allow_select_nested_tables: Optional[bool] = Field(default=UNSET, alias="AllowSelectNestedTables")
    """Set this attribute to true to enable replication of Oracle tables containing columns that are nested tables or
    defined types."""

    parallel_asm_read_threads: Optional[int] = Field(default=UNSET, alias="ParallelAsmReadThreads")
    """Set this attribute to change the number of threads that DMS configures to perform a change data capture (CDC)
    load using Oracle Automatic Storage Management (ASM). You can specify an integer value between 2 (the default) and 8
    (the maximum). Use this attribute together with the readAheadBlocks attribute."""

    read_ahead_blocks: Optional[int] = Field(default=UNSET, alias="ReadAheadBlocks")
    """Set this attribute to change the number of read-ahead blocks that DMS configures to perform a change data capture
    (CDC) load using Oracle Automatic Storage Management (ASM). You can specify an integer value between 1000 (the
    default) and 200,000 (the maximum)."""

    access_alternate_directly: Optional[bool] = Field(default=UNSET, alias="AccessAlternateDirectly")
    """Set this attribute to false in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle
    as the source. This tells the DMS instance to not access redo logs through any specified path prefix replacement
    using direct file access."""

    use_alternate_folder_for_online: Optional[bool] = Field(default=UNSET, alias="UseAlternateFolderForOnline")
    """Set this attribute to true in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle
    as the source. This tells the DMS instance to use any specified prefix replacement to access all online redo
    logs."""

    oracle_path_prefix: Optional[str] = Field(default=UNSET, alias="OraclePathPrefix")
    """Set this string attribute to the required value in order to use the Binary Reader to capture change data for an
    Amazon RDS for Oracle as the source. This value specifies the default Oracle root used to access the redo logs."""

    use_path_prefix: Optional[str] = Field(default=UNSET, alias="UsePathPrefix")
    """Set this string attribute to the required value in order to use the Binary Reader to capture change data for an
    Amazon RDS for Oracle as the source. This value specifies the path prefix used to replace the default Oracle root to
    access the redo logs."""

    replace_path_prefix: Optional[bool] = Field(default=UNSET, alias="ReplacePathPrefix")
    """Set this attribute to true in order to use the Binary Reader to capture change data for an Amazon RDS for Oracle
    as the source. This setting tells DMS instance to replace the default Oracle root with the specified usePathPrefix
    setting to access the redo logs."""

    enable_homogenous_tablespace: Optional[bool] = Field(default=UNSET, alias="EnableHomogenousTablespace")
    """Set this attribute to enable homogenous tablespace replication and create existing tables or indexes under the
    same tablespace on the target."""

    direct_path_no_log: Optional[bool] = Field(default=UNSET, alias="DirectPathNoLog")
    """When set to true, this attribute helps to increase the commit rate on the Oracle target database by writing
    directly to tables and not writing a trail to database logs."""

    archived_logs_only: Optional[bool] = Field(default=UNSET, alias="ArchivedLogsOnly")
    """When this field is set to True, DMS only accesses the archived redo logs. If the archived redo logs are stored on
    Automatic Storage Management (ASM) only, the DMS user account needs to be granted ASM privileges."""

    asm_password: Optional[str] = Field(default=UNSET, alias="AsmPassword")
    """For an Oracle source endpoint, your Oracle Automatic Storage Management (ASM) password. You can set this value
    from the asm_user_password value. You set this value as part of the comma-separated value that you set to the
    Password request parameter when you create the endpoint to access transaction logs using Binary Reader. For more
    information, see Configuration for change data capture (CDC) on an Oracle source database."""

    asm_server: Optional[str] = Field(default=UNSET, alias="AsmServer")
    """For an Oracle source endpoint, your ASM server address. You can set this value from the asm_server value. You set
    asm_server as part of the extra connection attribute string to access an Oracle server with Binary Reader that uses
    ASM. For more information, see Configuration for change data capture (CDC) on an Oracle source database."""

    asm_user: Optional[str] = Field(default=UNSET, alias="AsmUser")
    """For an Oracle source endpoint, your ASM user name. You can set this value from the asm_user value. You set
    asm_user as part of the extra connection attribute string to access an Oracle server with Binary Reader that uses
    ASM. For more information, see Configuration for change data capture (CDC) on an Oracle source database."""

    char_length_semantics: Optional[CharLengthSemanticsOrStr] = Field(default=UNSET, alias="CharLengthSemantics")
    """Specifies whether the length of a character column is in bytes or in characters. To indicate that the character
    column length is in characters, set this attribute to CHAR. Otherwise, the character column length is in bytes.
    Example: charLengthSemantics=CHAR;"""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Database name for the endpoint."""

    direct_path_parallel_load: Optional[bool] = Field(default=UNSET, alias="DirectPathParallelLoad")
    """When set to true, this attribute specifies a parallel load when useDirectPathFullLoad is set to Y. This attribute
    also only applies when you use the DMS parallel load feature. Note that the target table cannot have any constraints
    or indexes."""

    fail_tasks_on_lob_truncation: Optional[bool] = Field(default=UNSET, alias="FailTasksOnLobTruncation")
    """When set to true, this attribute causes a task to fail if the actual size of an LOB column is greater than the
    specified LobMaxSize. If a task is set to limited LOB mode and this option is set to true, the task fails instead of
    truncating the LOB data."""

    number_datatype_scale: Optional[int] = Field(default=UNSET, alias="NumberDatatypeScale")
    """Specifies the number scale. You can select a scale up to 38, or you can select FLOAT. By default, the NUMBER data
    type is converted to precision 38, scale 10. Example: numberDataTypeScale=12"""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Endpoint connection password."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Endpoint TCP port."""

    read_table_space_name: Optional[bool] = Field(default=UNSET, alias="ReadTableSpaceName")
    """When set to true, this attribute supports tablespace replication."""

    retry_interval: Optional[int] = Field(default=UNSET, alias="RetryInterval")
    """Specifies the number of seconds that the system waits before resending a query. Example: retryInterval=6;"""

    security_db_encryption: Optional[str] = Field(default=UNSET, alias="SecurityDbEncryption")
    """For an Oracle source endpoint, the transparent data encryption (TDE) password required by DMS to access Oracle
    redo logs encrypted by TDE using Binary Reader. It is also the TDE_Password part of the comma-separated value you
    set to the Password request parameter when you create the endpoint. The SecurityDbEncryption setting is related to
    this SecurityDbEncryptionName setting. For more information, see Supported encryption methods for using Oracle as a
    source for DMS in the Database Migration Service User Guide."""

    security_db_encryption_name: Optional[str] = Field(default=UNSET, alias="SecurityDbEncryptionName")
    """For an Oracle source endpoint, the name of a key used for the transparent data encryption (TDE) of the columns
    and tablespaces in an Oracle source database that is encrypted using TDE. The key value is the value of the
    SecurityDbEncryption setting. For more information on setting the key name value of SecurityDbEncryptionName, see
    the information and example for setting the securityDbEncryptionName extra connection attribute in Supported
    encryption methods for using Oracle as a source for DMS in the Database Migration Service User Guide."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """Fully qualified domain name of the endpoint. For an Amazon RDS Oracle instance, this is the output of
    DescribeDBInstances, in the Endpoint.Address field."""

    spatial_data_option_to_geo_json_function_name: Optional[str] = Field(
        default=UNSET, alias="SpatialDataOptionToGeoJsonFunctionName"
    )
    """Use this attribute to convert SDO_GEOMETRY to GEOJSON format. By default, DMS calls the SDO2GEOJSON custom
    function if present and accessible. Or you can create your own custom function that mimics the operation of
    SDOGEOJSON and set SpatialDataOptionToGeoJsonFunctionName to call it instead."""

    standby_delay_time: Optional[int] = Field(default=UNSET, alias="StandbyDelayTime")
    """Use this attribute to specify a time in minutes for the delay in standby sync. If the source is an Oracle Active
    Data Guard standby database, use this attribute to specify the time lag between primary and standby databases. In
    DMS, you can create an Oracle CDC task that uses an Active Data Guard standby instance as a source for replicating
    ongoing changes. Doing this eliminates the need to connect to an active database that might be in production."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """Endpoint connection user name."""

    use_b_file: Optional[bool] = Field(default=UNSET, alias="UseBFile")
    """Set this attribute to True to capture change data using the Binary Reader utility. Set UseLogminerReader to False
    to set this attribute to True. To use Binary Reader with Amazon RDS for Oracle as the source, you set additional
    attributes. For more information about using this setting with Oracle Automatic Storage Management (ASM), see Using
    Oracle LogMiner or DMS Binary Reader for CDC."""

    use_direct_path_full_load: Optional[bool] = Field(default=UNSET, alias="UseDirectPathFullLoad")
    """Set this attribute to True to have DMS use a direct path full load. Specify this value to use the direct path
    protocol in the Oracle Call Interface (OCI). By using this OCI protocol, you can bulk-load Oracle target tables
    during a full load."""

    use_logminer_reader: Optional[bool] = Field(default=UNSET, alias="UseLogminerReader")
    """Set this attribute to True to capture change data using the Oracle LogMiner utility (the default). Set this
    attribute to False if you want to access the redo logs as a binary file. When you set UseLogminerReader to False,
    also set UseBfile to True. For more information on this setting and using Oracle ASM, see Using Oracle LogMiner or
    DMS Binary Reader for CDC in the DMS User Guide."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the
    Oracle endpoint. You can specify one of two sets of values for these permissions. You can specify the values for
    this setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName,
    and Port. You can't specify both. For more"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the Oracle endpoint
    connection details."""

    secrets_manager_oracle_asm_access_role_arn: Optional[str] = Field(
        default=UNSET, alias="SecretsManagerOracleAsmAccessRoleArn"
    )
    """Required only if your Oracle endpoint uses Automatic Storage Management (ASM). The full ARN of the IAM role that
    specifies DMS as the trusted entity and grants the required permissions to access the SecretsManagerOracleAsmSecret.
    This SecretsManagerOracleAsmSecret has the secret value that allows access to the Oracle ASM of the endpoint. You
    can specify one of two sets of values for these permissions. You can specify the values for this setting and
    SecretsManagerOracleAsmSecretId. Or you can specify clear-text values for AsmUser, AsmPassword, and AsmServerName.
    You can't specify both. For more"""

    secrets_manager_oracle_asm_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerOracleAsmSecretId")
    """Required only if your Oracle endpoint uses Automatic Storage Management (ASM). The full ARN, partial ARN, or
    friendly name of the SecretsManagerOracleAsmSecret that contains the Oracle ASM connection details for the Oracle
    endpoint."""

    trim_space_in_char: Optional[bool] = Field(default=UNSET, alias="TrimSpaceInChar")
    """Use the TrimSpaceInChar source endpoint setting to trim data on CHAR and NCHAR data types during migration. The
    default value is true."""

    convert_timestamp_with_zone_to_utc: Optional[bool] = Field(default=UNSET, alias="ConvertTimestampWithZoneToUTC")
    """When true, converts timestamps with the timezone datatype to their UTC value."""

    open_transaction_window: Optional[int] = Field(default=UNSET, alias="OpenTransactionWindow")
    """The timeframe in minutes to check for open transactions for a CDC-only task. You can specify an integer value
    between 0 (the default) and 240 (the maximum). This parameter is only valid in DMS version 3.5.0 and later."""

    authentication_method: Optional[AuthenticationMethodOracleSettingsOrStr] = Field(
        default=UNSET, alias="AuthenticationMethod"
    )
    """Specifies the authentication method to be used with Oracle."""


class OracleSettingsDict(TypedDict):
    add_supplemental_logging: NotRequired[bool]
    archived_log_dest_id: NotRequired[int]
    additional_archived_log_dest_id: NotRequired[int]
    extra_archived_log_dest_ids: NotRequired[list[int]]
    allow_select_nested_tables: NotRequired[bool]
    parallel_asm_read_threads: NotRequired[int]
    read_ahead_blocks: NotRequired[int]
    access_alternate_directly: NotRequired[bool]
    use_alternate_folder_for_online: NotRequired[bool]
    oracle_path_prefix: NotRequired[str]
    use_path_prefix: NotRequired[str]
    replace_path_prefix: NotRequired[bool]
    enable_homogenous_tablespace: NotRequired[bool]
    direct_path_no_log: NotRequired[bool]
    archived_logs_only: NotRequired[bool]
    asm_password: NotRequired[str]
    asm_server: NotRequired[str]
    asm_user: NotRequired[str]
    char_length_semantics: NotRequired[CharLengthSemanticsOrStr]
    database_name: NotRequired[str]
    direct_path_parallel_load: NotRequired[bool]
    fail_tasks_on_lob_truncation: NotRequired[bool]
    number_datatype_scale: NotRequired[int]
    password: NotRequired[str]
    port: NotRequired[int]
    read_table_space_name: NotRequired[bool]
    retry_interval: NotRequired[int]
    security_db_encryption: NotRequired[str]
    security_db_encryption_name: NotRequired[str]
    server_name: NotRequired[str]
    spatial_data_option_to_geo_json_function_name: NotRequired[str]
    standby_delay_time: NotRequired[int]
    username: NotRequired[str]
    use_b_file: NotRequired[bool]
    use_direct_path_full_load: NotRequired[bool]
    use_logminer_reader: NotRequired[bool]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
    secrets_manager_oracle_asm_access_role_arn: NotRequired[str]
    secrets_manager_oracle_asm_secret_id: NotRequired[str]
    trim_space_in_char: NotRequired[bool]
    convert_timestamp_with_zone_to_utc: NotRequired[bool]
    open_transaction_window: NotRequired[int]
    authentication_method: NotRequired[AuthenticationMethodOracleSettingsOrStr]
