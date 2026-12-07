from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ssl_mode_oracle_data_provider_settings import SslModeOracleDataProviderSettingsOrStr


class OracleDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the Oracle server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the Oracle data provider."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the Oracle data provider."""

    ssl_mode: Optional[SslModeOracleDataProviderSettingsOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the Oracle data provider. The default value is none."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""

    asm_server: Optional[str] = Field(default=UNSET, alias="AsmServer")
    """The address of your Oracle Automatic Storage Management (ASM) server. You can set this value from the asm_server
    value. You set asm_server as part of the extra connection attribute string to access an Oracle server with Binary
    Reader that uses ASM. For more information, see Configuration for change data capture (CDC) on an Oracle source
    database."""

    secrets_manager_oracle_asm_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerOracleAsmSecretId")
    """The identifier of the secret in Secrets Manager that contains the Oracle ASM connection details. Required only if
    your data provider uses the Oracle ASM server."""

    secrets_manager_oracle_asm_access_role_arn: Optional[str] = Field(
        default=UNSET, alias="SecretsManagerOracleAsmAccessRoleArn"
    )
    """The ARN of the IAM role that provides access to the secret in Secrets Manager that contains the Oracle ASM
    connection details."""

    secrets_manager_security_db_encryption_secret_id: Optional[str] = Field(
        default=UNSET, alias="SecretsManagerSecurityDbEncryptionSecretId"
    )
    """The identifier of the secret in Secrets Manager that contains the transparent data encryption (TDE) password. DMS
    requires this password to access Oracle redo logs encrypted by TDE using Binary Reader."""

    secrets_manager_security_db_encryption_access_role_arn: Optional[str] = Field(
        default=UNSET, alias="SecretsManagerSecurityDbEncryptionAccessRoleArn"
    )
    """The ARN of the IAM role that provides access to the secret in Secrets Manager that contains the TDE password."""

    s3_path: Optional[str] = Field(default=UNSET, alias="S3Path")
    """The path for the Amazon S3 bucket that the application uses for accessing the user-defined schema."""

    s3_access_role_arn: Optional[str] = Field(default=UNSET, alias="S3AccessRoleArn")
    """The ARN for the role the application uses to access its Amazon S3 bucket."""


class OracleDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    ssl_mode: NotRequired[SslModeOracleDataProviderSettingsOrStr]
    certificate_arn: NotRequired[str]
    asm_server: NotRequired[str]
    secrets_manager_oracle_asm_secret_id: NotRequired[str]
    secrets_manager_oracle_asm_access_role_arn: NotRequired[str]
    secrets_manager_security_db_encryption_secret_id: NotRequired[str]
    secrets_manager_security_db_encryption_access_role_arn: NotRequired[str]
    s3_path: NotRequired[str]
    s3_access_role_arn: NotRequired[str]
