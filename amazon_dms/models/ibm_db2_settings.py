from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IbmDb2Settings(SdkBaseModel):
    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Database name for the endpoint."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """Endpoint connection password."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Endpoint TCP port. The default value is 50000."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """Fully qualified domain name of the endpoint."""

    set_data_capture_changes: Optional[bool] = Field(default=UNSET, alias="SetDataCaptureChanges")
    """Enables ongoing replication (CDC) as a BOOLEAN value. The default is true."""

    current_lsn: Optional[str] = Field(default=UNSET, alias="CurrentLsn")
    """For ongoing replication (CDC), use CurrentLSN to specify a log sequence number (LSN) where you want the
    replication to start."""

    max_k_bytes_per_read: Optional[int] = Field(default=UNSET, alias="MaxKBytesPerRead")
    """Maximum number of bytes per read, as a NUMBER value. The default is 64 KB."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """Endpoint connection user name."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the Db2
    LUW endpoint. You can specify one of two sets of values for these permissions. You can specify the values for this
    setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName, and
    Port. You can't specify both. For more"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the Db2 LUW endpoint
    connection details."""

    load_timeout: Optional[int] = Field(default=UNSET, alias="LoadTimeout")
    """The amount of time (in milliseconds) before DMS times out operations performed by DMS on the Db2 target. The
    default value is 1200 (20 minutes)."""

    write_buffer_size: Optional[int] = Field(default=UNSET, alias="WriteBufferSize")
    """The size (in KB) of the in-memory file write buffer used when generating .csv files on the local disk on the DMS
    replication instance. The default value is 1024 (1 MB)."""

    max_file_size: Optional[int] = Field(default=UNSET, alias="MaxFileSize")
    """Specifies the maximum size (in KB) of .csv files used to transfer data to Db2 LUW."""

    keep_csv_files: Optional[bool] = Field(default=UNSET, alias="KeepCsvFiles")
    """If true, DMS saves any .csv files to the Db2 LUW target that were used to replicate data. DMS uses these files
    for analysis and troubleshooting. The default value is false."""


class IbmDb2SettingsDict(TypedDict):
    database_name: NotRequired[str]
    password: NotRequired[str]
    port: NotRequired[int]
    server_name: NotRequired[str]
    set_data_capture_changes: NotRequired[bool]
    current_lsn: NotRequired[str]
    max_k_bytes_per_read: NotRequired[int]
    username: NotRequired[str]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
    load_timeout: NotRequired[int]
    write_buffer_size: NotRequired[int]
    max_file_size: NotRequired[int]
    keep_csv_files: NotRequired[bool]
