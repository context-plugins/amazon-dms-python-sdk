from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_mechanism_aws_database_migration_service_data_provider_api import (
    AuthMechanismAwsDatabaseMigrationServiceDataProviderApiOrStr,
)
from .enums.auth_type_aws_database_migration_service_data_provider_api import (
    AuthTypeAwsDatabaseMigrationServiceDataProviderApiOrStr,
)
from .enums.ssl_mode_mongo_db_data_provider_settings import SslModeMongoDbDataProviderSettingsOrStr


class MongoDbDataProviderSettings(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the MongoDB server."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the MongoDB data provider."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the MongoDB data provider."""

    ssl_mode: Optional[SslModeMongoDbDataProviderSettingsOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the MongoDB data provider. The default value is none."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""

    auth_type: Optional[AuthTypeAwsDatabaseMigrationServiceDataProviderApiOrStr] = Field(
        default=UNSET, alias="AuthType"
    )
    """The authentication type for the database connection. Valid values are PASSWORD or NO."""

    auth_source: Optional[str] = Field(default=UNSET, alias="AuthSource")
    """The MongoDB database name. This setting isn't used when AuthType is set to "no". The default is "admin"."""

    auth_mechanism: Optional[AuthMechanismAwsDatabaseMigrationServiceDataProviderApiOrStr] = Field(
        default=UNSET, alias="AuthMechanism"
    )
    """The authentication method for connecting to the data provider. Valid values are DEFAULT, MONGODB_CR, or
    SCRAM_SHA_1."""


class MongoDbDataProviderSettingsDict(TypedDict):
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    ssl_mode: NotRequired[SslModeMongoDbDataProviderSettingsOrStr]
    certificate_arn: NotRequired[str]
    auth_type: NotRequired[AuthTypeAwsDatabaseMigrationServiceDataProviderApiOrStr]
    auth_source: NotRequired[str]
    auth_mechanism: NotRequired[AuthMechanismAwsDatabaseMigrationServiceDataProviderApiOrStr]
