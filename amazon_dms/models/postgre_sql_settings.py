from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_method import AuthenticationMethodOrStr
from .enums.database_mode import DatabaseModeOrStr
from .enums.map_long_varchar_as import MapLongVarcharAsOrStr
from .enums.plugin_name import PluginNameOrStr


class PostgreSqlSettings(SdkBaseModel):
    after_connect_script: Optional[str] = Field(default=UNSET, alias="AfterConnectScript")
    """For use with change data capture (CDC) only, this attribute has DMS bypass foreign keys and user triggers to
    reduce the time it takes to bulk load data. Example: afterConnectScript=SET session_replication_role='replica'"""

    capture_ddls: Optional[bool] = Field(default=UNSET, alias="CaptureDdls")
    """To capture DDL events, DMS creates various artifacts in the PostgreSQL database when the task starts. You can
    later remove these artifacts. The default value is true. If this value is set to N, you don't have to create tables
    or triggers on the source database."""

    max_file_size: Optional[int] = Field(default=UNSET, alias="MaxFileSize")
    """Specifies the maximum size (in KB) of any .csv file used to transfer data to PostgreSQL. The default value is
    32,768 KB (32 MB). Example: maxFileSize=512"""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Database name for the endpoint."""

    ddl_artifacts_schema: Optional[str] = Field(default=UNSET, alias="DdlArtifactsSchema")
    """The schema in which the operational DDL database artifacts are created. The default value is public. Example:
    ddlArtifactsSchema=xyzddlschema;"""

    execute_timeout: Optional[int] = Field(default=UNSET, alias="ExecuteTimeout")
    """Sets the client statement timeout for the PostgreSQL instance, in seconds. The default value is 60 seconds.
    Example: executeTimeout=100;"""

    fail_tasks_on_lob_truncation: Optional[bool] = Field(default=UNSET, alias="FailTasksOnLobTruncation")
    """When set to true, this value causes a task to fail if the actual size of a LOB column is greater than the
    specified LobMaxSize. The default value is false. If task is set to Limited LOB mode and this option is set to true,
    the task fails instead of truncating the LOB data."""

    heartbeat_enable: Optional[bool] = Field(default=UNSET, alias="HeartbeatEnable")
    """The write-ahead log (WAL) heartbeat feature mimics a dummy transaction. By doing this, it prevents idle logical
    replication slots from holding onto old WAL logs, which can result in storage full situations on the source. This
    heartbeat keeps restart_lsn moving and prevents storage full scenarios. The default value is false."""

    heartbeat_schema: Optional[str] = Field(default=UNSET, alias="HeartbeatSchema")
    """Sets the schema in which the heartbeat artifacts are created. The default value is public."""

    heartbeat_frequency: Optional[int] = Field(default=UNSET, alias="HeartbeatFrequency")
    """Sets the WAL heartbeat frequency (in minutes). The default value is 5 minutes."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Endpoint connection password."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Endpoint TCP port. The default is 5432."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The host name of the endpoint database. For an Amazon RDS PostgreSQL instance, this is the output of
    DescribeDBInstances, in the Endpoint.Address field. For an Aurora PostgreSQL instance, this is the output of
    DescribeDBClusters, in the Endpoint field."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """Endpoint connection user name."""

    slot_name: Optional[str] = Field(default=UNSET, alias="SlotName")
    """Sets the name of a previously created logical replication slot for a change data capture (CDC) load of the
    PostgreSQL source instance. When used with the CdcStartPosition request parameter for the DMS API , this attribute
    also makes it possible to use native CDC start points. DMS verifies that the specified logical replication slot
    exists before starting the CDC load task. It also verifies that the task was created with a valid setting of
    CdcStartPosition. If the specified slot doesn't exist or the task doesn't have a valid CdcStartPosition setting, DMS
    raises an error. For more information ab"""

    plugin_name: Optional[PluginNameOrStr] = Field(default=UNSET, alias="PluginName")
    """Specifies the plugin to use to create a replication slot. The default value is pglogical."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the
    PostgreSQL endpoint. You can specify one of two sets of values for these permissions. You can specify the values for
    this setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName,
    and Port. You can't specify both. For m"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the PostgreSQL endpoint
    connection details."""

    trim_space_in_char: Optional[bool] = Field(default=UNSET, alias="TrimSpaceInChar")
    """Use the TrimSpaceInChar source endpoint setting to trim data on CHAR and NCHAR data types during migration. The
    default value is true."""

    map_boolean_as_boolean: Optional[bool] = Field(default=UNSET, alias="MapBooleanAsBoolean")
    """When true, lets PostgreSQL migrate the boolean type as boolean. By default, PostgreSQL migrates booleans as
    varchar(5). You must set this setting on both the source and target endpoints for it to take effect. The default
    value is false."""

    map_jsonb_as_clob: Optional[bool] = Field(default=UNSET, alias="MapJsonbAsClob")
    """When true, DMS migrates JSONB values as CLOB. The default value is false."""

    map_long_varchar_as: Optional[MapLongVarcharAsOrStr] = Field(default=UNSET, alias="MapLongVarcharAs")
    """Sets what datatype to map LONG values as. The default value is wstring."""

    database_mode: Optional[DatabaseModeOrStr] = Field(default=UNSET, alias="DatabaseMode")
    """Specifies the default behavior of the replication's handling of PostgreSQL- compatible endpoints that require
    some additional configuration, such as Babelfish endpoints."""

    babelfish_database_name: Optional[str] = Field(default=UNSET, alias="BabelfishDatabaseName")
    """The Babelfish for Aurora PostgreSQL database name for the endpoint."""

    disable_unicode_source_filter: Optional[bool] = Field(default=UNSET, alias="DisableUnicodeSourceFilter")
    """Disables the Unicode source filter with PostgreSQL, for values passed into the Selection rule filter on Source
    Endpoint column values. By default DMS performs source filter comparisons using a Unicode string which can cause
    look ups to ignore the indexes in the text columns and slow down migrations. Unicode support should only be disabled
    when using a selection rule filter is on a text column in the Source database that is indexed."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The IAM role arn you can use to authenticate the connection to your endpoint. Ensure to include iam:PassRole and
    rds-db:connect actions in permission policy."""

    authentication_method: Optional[AuthenticationMethodOrStr] = Field(default=UNSET, alias="AuthenticationMethod")
    """This attribute allows you to specify the authentication method as "iam auth"."""


class PostgreSqlSettingsDict(TypedDict):
    after_connect_script: NotRequired[str]
    capture_ddls: NotRequired[bool]
    max_file_size: NotRequired[int]
    database_name: NotRequired[str]
    ddl_artifacts_schema: NotRequired[str]
    execute_timeout: NotRequired[int]
    fail_tasks_on_lob_truncation: NotRequired[bool]
    heartbeat_enable: NotRequired[bool]
    heartbeat_schema: NotRequired[str]
    heartbeat_frequency: NotRequired[int]
    password: NotRequired[str]
    port: NotRequired[int]
    server_name: NotRequired[str]
    username: NotRequired[str]
    slot_name: NotRequired[str]
    plugin_name: NotRequired[PluginNameOrStr]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
    trim_space_in_char: NotRequired[bool]
    map_boolean_as_boolean: NotRequired[bool]
    map_jsonb_as_clob: NotRequired[bool]
    map_long_varchar_as: NotRequired[MapLongVarcharAsOrStr]
    database_mode: NotRequired[DatabaseModeOrStr]
    babelfish_database_name: NotRequired[str]
    disable_unicode_source_filter: NotRequired[bool]
    service_access_role_arn: NotRequired[str]
    authentication_method: NotRequired[AuthenticationMethodOrStr]
