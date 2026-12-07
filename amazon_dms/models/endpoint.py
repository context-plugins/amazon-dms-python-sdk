from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dms_transfer_settings import DmsTransferSettings, DmsTransferSettingsDict
from .doc_db_settings import DocDbSettings, DocDbSettingsDict
from .dynamo_db_settings import DynamoDbSettings, DynamoDbSettingsDict
from .elasticsearch_settings import ElasticsearchSettings, ElasticsearchSettingsDict
from .enums.endpoint_type import EndpointTypeOrStr
from .enums.ssl_mode_variant_jbqikv import SslModeVariantJbqikvOrStr
from .gcp_my_sql_settings import GcpMySqlSettings, GcpMySqlSettingsDict
from .ibm_db2_settings import IbmDb2Settings, IbmDb2SettingsDict
from .kafka_settings import KafkaSettings, KafkaSettingsDict
from .kinesis_settings import KinesisSettings, KinesisSettingsDict
from .lakehouse_settings import LakehouseSettings, LakehouseSettingsDict
from .microsoft_sql_server_settings import MicrosoftSqlServerSettings, MicrosoftSqlServerSettingsDict
from .mongo_db_settings import MongoDbSettings, MongoDbSettingsDict
from .my_sql_settings import MySqlSettings, MySqlSettingsDict
from .neptune_settings import NeptuneSettings, NeptuneSettingsDict
from .oracle_settings import OracleSettings, OracleSettingsDict
from .postgre_sql_settings import PostgreSqlSettings, PostgreSqlSettingsDict
from .redis_settings import RedisSettings, RedisSettingsDict
from .redshift_settings import RedshiftSettings, RedshiftSettingsDict
from .s3_settings import S3Settings, S3SettingsDict
from .sybase_settings import SybaseSettings, SybaseSettingsDict
from .timestream_settings import TimestreamSettings, TimestreamSettingsDict


class Endpoint(SdkBaseModel):
    endpoint_identifier: Optional[str] = Field(default=UNSET, alias="EndpointIdentifier")
    """The database endpoint identifier. Identifiers must begin with a letter and must contain only ASCII letters,
    digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens."""

    endpoint_type: Optional[EndpointTypeOrStr] = Field(default=UNSET, alias="EndpointType")
    """The type of endpoint. Valid values are source and target."""

    engine_name: Optional[str] = Field(default=UNSET, alias="EngineName")
    """The database engine name. Valid values, depending on the EndpointType, include "mysql", "oracle", "postgres",
    "mariadb", "aurora", "aurora-postgresql", "redshift", "redshift-serverless", "s3", "db2", "db2-zos", "azuredb",
    "sybase", "dynamodb", "mongodb", "kinesis", "kafka", "elasticsearch", "documentdb", "sqlserver", "neptune", and
    "babelfish"."""

    engine_display_name: Optional[str] = Field(default=UNSET, alias="EngineDisplayName")
    """The expanded name for the engine name. For example, if the EngineName parameter is "aurora", this value would be
    "Amazon Aurora MySQL"."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name used to connect to the endpoint."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the server at the endpoint."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value used to access the endpoint."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The name of the database at the endpoint."""

    extra_connection_attributes: Optional[str] = Field(default=UNSET, alias="ExtraConnectionAttributes")
    """Additional connection attributes used to connect to the endpoint."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the endpoint."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An KMS key identifier that is used to encrypt the connection parameters for the endpoint. If you don't specify a
    value for the KmsKeyId parameter, then DMS uses your default encryption key. KMS creates the default encryption key
    for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for
    each Amazon Web Services Region."""

    endpoint_arn: Optional[str] = Field(default=UNSET, alias="EndpointArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the endpoint."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) used for SSL connection to the endpoint."""

    ssl_mode: Optional[SslModeVariantJbqikvOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the endpoint. The default value is none."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) used by the service to access the IAM role. The role must allow the iam:PassRole
    action."""

    external_table_definition: Optional[str] = Field(default=UNSET, alias="ExternalTableDefinition")
    """The external table definition."""

    external_id: Optional[str] = Field(default=UNSET, alias="ExternalId")
    """Value returned by a call to CreateEndpoint that can be used for cross-account validation. Use it on a subsequent
    call to CreateEndpoint to create the endpoint with a cross-account."""

    is_read_only: Optional[bool] = Field(default=UNSET, alias="IsReadOnly")
    """Indicates whether the endpoint is read-only. When set to true, this endpoint is managed by DMS as part of a
    zero-ETL integration and cannot be modified or deleted directly. You can only modify or delete read-only endpoints
    through their associated zero-ETL integration."""

    dynamo_db_settings: Optional[DynamoDbSettings] = Field(default=UNSET, alias="DynamoDbSettings")
    s3_settings: Optional[S3Settings] = Field(default=UNSET, alias="S3Settings")
    dms_transfer_settings: Optional[DmsTransferSettings] = Field(default=UNSET, alias="DmsTransferSettings")
    mongo_db_settings: Optional[MongoDbSettings] = Field(default=UNSET, alias="MongoDbSettings")
    kinesis_settings: Optional[KinesisSettings] = Field(default=UNSET, alias="KinesisSettings")
    kafka_settings: Optional[KafkaSettings] = Field(default=UNSET, alias="KafkaSettings")
    elasticsearch_settings: Optional[ElasticsearchSettings] = Field(default=UNSET, alias="ElasticsearchSettings")
    neptune_settings: Optional[NeptuneSettings] = Field(default=UNSET, alias="NeptuneSettings")
    redshift_settings: Optional[RedshiftSettings] = Field(default=UNSET, alias="RedshiftSettings")
    postgre_sql_settings: Optional[PostgreSqlSettings] = Field(default=UNSET, alias="PostgreSQLSettings")
    my_sql_settings: Optional[MySqlSettings] = Field(default=UNSET, alias="MySQLSettings")
    oracle_settings: Optional[OracleSettings] = Field(default=UNSET, alias="OracleSettings")
    sybase_settings: Optional[SybaseSettings] = Field(default=UNSET, alias="SybaseSettings")
    microsoft_sql_server_settings: Optional[MicrosoftSqlServerSettings] = Field(
        default=UNSET, alias="MicrosoftSQLServerSettings"
    )
    ibm_db2_settings: Optional[IbmDb2Settings] = Field(default=UNSET, alias="IBMDb2Settings")
    doc_db_settings: Optional[DocDbSettings] = Field(default=UNSET, alias="DocDbSettings")
    redis_settings: Optional[RedisSettings] = Field(default=UNSET, alias="RedisSettings")
    gcp_my_sql_settings: Optional[GcpMySqlSettings] = Field(default=UNSET, alias="GcpMySQLSettings")
    timestream_settings: Optional[TimestreamSettings] = Field(default=UNSET, alias="TimestreamSettings")
    lakehouse_settings: Optional[LakehouseSettings] = Field(default=UNSET, alias="LakehouseSettings")


class EndpointDict(TypedDict):
    endpoint_identifier: NotRequired[str]
    endpoint_type: NotRequired[EndpointTypeOrStr]
    engine_name: NotRequired[str]
    engine_display_name: NotRequired[str]
    username: NotRequired[str]
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    extra_connection_attributes: NotRequired[str]
    status: NotRequired[str]
    kms_key_id: NotRequired[str]
    endpoint_arn: NotRequired[str]
    certificate_arn: NotRequired[str]
    ssl_mode: NotRequired[SslModeVariantJbqikvOrStr]
    service_access_role_arn: NotRequired[str]
    external_table_definition: NotRequired[str]
    external_id: NotRequired[str]
    is_read_only: NotRequired[bool]
    dynamo_db_settings: NotRequired[DynamoDbSettingsDict]
    s3_settings: NotRequired[S3SettingsDict]
    dms_transfer_settings: NotRequired[DmsTransferSettingsDict]
    mongo_db_settings: NotRequired[MongoDbSettingsDict]
    kinesis_settings: NotRequired[KinesisSettingsDict]
    kafka_settings: NotRequired[KafkaSettingsDict]
    elasticsearch_settings: NotRequired[ElasticsearchSettingsDict]
    neptune_settings: NotRequired[NeptuneSettingsDict]
    redshift_settings: NotRequired[RedshiftSettingsDict]
    postgre_sql_settings: NotRequired[PostgreSqlSettingsDict]
    my_sql_settings: NotRequired[MySqlSettingsDict]
    oracle_settings: NotRequired[OracleSettingsDict]
    sybase_settings: NotRequired[SybaseSettingsDict]
    microsoft_sql_server_settings: NotRequired[MicrosoftSqlServerSettingsDict]
    ibm_db2_settings: NotRequired[IbmDb2SettingsDict]
    doc_db_settings: NotRequired[DocDbSettingsDict]
    redis_settings: NotRequired[RedisSettingsDict]
    gcp_my_sql_settings: NotRequired[GcpMySqlSettingsDict]
    timestream_settings: NotRequired[TimestreamSettingsDict]
    lakehouse_settings: NotRequired[LakehouseSettingsDict]
