from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_method import AuthenticationMethodOrStr
from .enums.target_db_type import TargetDbTypeOrStr


class MySqlSettings(SdkBaseModel):
    after_connect_script: Optional[str] = Field(default=UNSET, alias="AfterConnectScript")
    """Specifies a script to run immediately after DMS connects to the endpoint. The migration task continues running
    regardless if the SQL statement succeeds or fails. For this parameter, provide the code of the script itself, not
    the name of a file containing the script."""

    clean_source_metadata_on_mismatch: Optional[bool] = Field(default=UNSET, alias="CleanSourceMetadataOnMismatch")
    """Cleans and recreates table metadata information on the replication instance when a mismatch occurs. For example,
    in a situation where running an alter DDL on the table could result in different information about the table cached
    in the replication instance."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Database name for the endpoint. For a MySQL source or target endpoint, don't explicitly specify the database
    using the DatabaseName request parameter on either the CreateEndpoint or ModifyEndpoint API call. Specifying
    DatabaseName when you create or modify a MySQL endpoint replicates all the task tables to this single database. For
    MySQL endpoints, you specify the database only when you specify the schema in the table-mapping rules of the DMS
    task."""

    events_poll_interval: Optional[int] = Field(default=UNSET, alias="EventsPollInterval")
    """Specifies how often to check the binary log for new changes/events when the database is idle. The default is five
    seconds. Example: eventsPollInterval=5; In the example, DMS checks for changes in the binary logs every five
    seconds."""

    target_db_type: Optional[TargetDbTypeOrStr] = Field(default=UNSET, alias="TargetDbType")
    """Specifies where to migrate source tables on the target, either to a single database or multiple databases. If you
    specify SPECIFIC_DATABASE, specify the database name using the DatabaseName parameter of the Endpoint object.
    Example: targetDbType=MULTIPLE_DATABASES"""

    max_file_size: Optional[int] = Field(default=UNSET, alias="MaxFileSize")
    """Specifies the maximum size (in KB) of any .csv file used to transfer data to a MySQL-compatible database.
    Example: maxFileSize=512"""

    parallel_load_threads: Optional[int] = Field(default=UNSET, alias="ParallelLoadThreads")
    """Improves performance when loading data into the MySQL-compatible target database. Specifies how many threads to
    use to load the data into the MySQL-compatible target database. Setting a large number of threads can have an
    adverse effect on database performance, because a separate connection is required for each thread. The default is
    one. Example: parallelLoadThreads=1"""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Endpoint connection password."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Endpoint TCP port."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The host name of the endpoint database. For an Amazon RDS MySQL instance, this is the output of
    DescribeDBInstances, in the Endpoint.Address field. For an Aurora MySQL instance, this is the output of
    DescribeDBClusters, in the Endpoint field."""

    server_timezone: Optional[str] = Field(default=UNSET, alias="ServerTimezone")
    """Specifies the time zone for the source MySQL database. Example: serverTimezone=US/Pacific; Note: Do not enclose
    time zones in single quotes."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """Endpoint connection user name."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the MySQL
    endpoint. You can specify one of two sets of values for these permissions. You can specify the values for this
    setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName, and
    Port. You can't specify both. For more i"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the MySQL endpoint
    connection details."""

    execute_timeout: Optional[int] = Field(default=UNSET, alias="ExecuteTimeout")
    """Sets the client statement timeout (in seconds) for a MySQL source endpoint."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The IAM role you can use to authenticate when connecting to your endpoint. Ensure to include iam:PassRole and
    rds-db:connect actions in permission policy."""

    authentication_method: Optional[AuthenticationMethodOrStr] = Field(default=UNSET, alias="AuthenticationMethod")
    """This attribute allows you to specify the authentication method as "iam auth"."""


class MySqlSettingsDict(TypedDict):
    after_connect_script: NotRequired[str]
    clean_source_metadata_on_mismatch: NotRequired[bool]
    database_name: NotRequired[str]
    events_poll_interval: NotRequired[int]
    target_db_type: NotRequired[TargetDbTypeOrStr]
    max_file_size: NotRequired[int]
    parallel_load_threads: NotRequired[int]
    password: NotRequired[str]
    port: NotRequired[int]
    server_name: NotRequired[str]
    server_timezone: NotRequired[str]
    username: NotRequired[str]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
    execute_timeout: NotRequired[int]
    service_access_role_arn: NotRequired[str]
    authentication_method: NotRequired[AuthenticationMethodOrStr]
