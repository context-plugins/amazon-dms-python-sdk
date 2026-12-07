from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_method_microsoft_sql_server_settings import (
    AuthenticationMethodMicrosoftSqlServerSettingsOrStr,
)
from .enums.safeguard_policy import SafeguardPolicyOrStr
from .enums.tlog_access_mode import TlogAccessModeOrStr


class MicrosoftSqlServerSettings(SdkBaseModel):
    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Endpoint TCP port."""

    bcp_packet_size: Optional[int] = Field(default=UNSET, alias="BcpPacketSize")
    """The maximum size of the packets (in bytes) used to transfer data using BCP."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Database name for the endpoint."""

    control_tables_file_group: Optional[str] = Field(default=UNSET, alias="ControlTablesFileGroup")
    """Specifies a file group for the DMS internal tables. When the replication task starts, all the internal DMS
    control tables (awsdms_ apply_exception, awsdms_apply, awsdms_changes) are created for the specified file group."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Endpoint connection password."""

    query_single_always_on_node: Optional[bool] = Field(default=UNSET, alias="QuerySingleAlwaysOnNode")
    """Cleans and recreates table metadata information on the replication instance when a mismatch occurs. An example is
    a situation where running an alter DDL statement on a table might result in different information about the table
    cached in the replication instance."""

    read_backup_only: Optional[bool] = Field(default=UNSET, alias="ReadBackupOnly")
    """When this attribute is set to Y, DMS only reads changes from transaction log backups and doesn't read from the
    active transaction log file during ongoing replication. Setting this parameter to Y enables you to control active
    transaction log file growth during full load and ongoing replication tasks. However, it can add some source latency
    to ongoing replication."""

    safeguard_policy: Optional[SafeguardPolicyOrStr] = Field(default=UNSET, alias="SafeguardPolicy")
    """Use this attribute to minimize the need to access the backup log and enable DMS to prevent truncation using one
    of the following two methods. Start transactions in the database: This is the default method. When this method is
    used, DMS prevents TLOG truncation by mimicking a transaction in the database. As long as such a transaction is
    open, changes that appear after the transaction started aren't truncated. If you need Microsoft Replication to be
    enabled in your database, then you must choose this method. Exclusively use sp_repldone within a single task: When
    this method is used, DMS reads th"""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """Fully qualified domain name of the endpoint. For an Amazon RDS SQL Server instance, this is the output of
    DescribeDBInstances, in the Endpoint.Address field."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """Endpoint connection user name."""

    use_bcp_full_load: Optional[bool] = Field(default=UNSET, alias="UseBcpFullLoad")
    """Use this to attribute to transfer data for full-load operations using BCP. When the target table contains an
    identity column that does not exist in the source table, you must disable the use BCP for loading table option."""

    use_third_party_backup_device: Optional[bool] = Field(default=UNSET, alias="UseThirdPartyBackupDevice")
    """When this attribute is set to Y, DMS processes third-party transaction log backups if they are created in native
    format."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the SQL
    Server endpoint. You can specify one of two sets of values for these permissions. You can specify the values for
    this setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName,
    and Port. You can't specify both. For m"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the SQL Server endpoint
    connection details."""

    trim_space_in_char: Optional[bool] = Field(default=UNSET, alias="TrimSpaceInChar")
    """Use the TrimSpaceInChar source endpoint setting to right-trim data on CHAR and NCHAR data types during migration.
    Setting TrimSpaceInChar does not left-trim data. The default value is true."""

    tlog_access_mode: Optional[TlogAccessModeOrStr] = Field(default=UNSET, alias="TlogAccessMode")
    """Indicates the mode used to fetch CDC data."""

    force_lob_lookup: Optional[bool] = Field(default=UNSET, alias="ForceLobLookup")
    """Forces LOB lookup on inline LOB."""

    authentication_method: Optional[AuthenticationMethodMicrosoftSqlServerSettingsOrStr] = Field(
        default=UNSET, alias="AuthenticationMethod"
    )
    """Specifies the authentication method to be used with Microsoft SQL Server."""


class MicrosoftSqlServerSettingsDict(TypedDict):
    port: NotRequired[int]
    bcp_packet_size: NotRequired[int]
    database_name: NotRequired[str]
    control_tables_file_group: NotRequired[str]
    password: NotRequired[str]
    query_single_always_on_node: NotRequired[bool]
    read_backup_only: NotRequired[bool]
    safeguard_policy: NotRequired[SafeguardPolicyOrStr]
    server_name: NotRequired[str]
    username: NotRequired[str]
    use_bcp_full_load: NotRequired[bool]
    use_third_party_backup_device: NotRequired[bool]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
    trim_space_in_char: NotRequired[bool]
    tlog_access_mode: NotRequired[TlogAccessModeOrStr]
    force_lob_lookup: NotRequired[bool]
    authentication_method: NotRequired[AuthenticationMethodMicrosoftSqlServerSettingsOrStr]
