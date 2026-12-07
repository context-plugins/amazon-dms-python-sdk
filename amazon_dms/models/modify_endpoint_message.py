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


class ModifyEndpointMessage(SdkBaseModel):
    endpoint_arn: str = Field(alias="EndpointArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the endpoint."""

    endpoint_identifier: Optional[str] = Field(default=UNSET, alias="EndpointIdentifier")
    """The database endpoint identifier. Identifiers must begin with a letter and must contain only ASCII letters,
    digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens."""

    endpoint_type: Optional[EndpointTypeOrStr] = Field(default=UNSET, alias="EndpointType")
    """The type of endpoint. Valid values are source and target."""

    engine_name: Optional[str] = Field(default=UNSET, alias="EngineName")
    """The database engine name. Valid values, depending on the EndpointType, include "mysql", "oracle", "postgres",
    "mariadb", "aurora", "aurora-postgresql", "redshift", "s3", "db2", "db2-zos", "azuredb", "sybase", "dynamodb",
    "mongodb", "kinesis", "kafka", "elasticsearch", "documentdb", "sqlserver", "neptune", and "babelfish"."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name to be used to login to the endpoint database."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password to be used to login to the endpoint database."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the server where the endpoint database resides."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port used by the endpoint database."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The name of the endpoint database. For a MySQL source or target endpoint, do not specify DatabaseName."""

    extra_connection_attributes: Optional[str] = Field(default=UNSET, alias="ExtraConnectionAttributes")
    """Additional attributes associated with the connection. To reset this parameter, pass the empty string ("") as an
    argument."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate used for SSL connection."""

    ssl_mode: Optional[SslModeVariantJbqikvOrStr] = Field(default=UNSET, alias="SslMode")
    """The SSL mode used to connect to the endpoint. The default value is none."""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) for the IAM role you want to use to modify the endpoint. The role must allow the
    iam:PassRole action."""

    external_table_definition: Optional[str] = Field(default=UNSET, alias="ExternalTableDefinition")
    """The external table definition."""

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
    exact_settings: Optional[bool] = Field(default=UNSET, alias="ExactSettings")
    """If this attribute is Y, the current call to ModifyEndpoint replaces all existing endpoint settings with the exact
    settings that you specify in this call. If this attribute is N, the current call to ModifyEndpoint does two things:
    It replaces any endpoint settings that already exist with new values, for settings with the same names. It creates
    new endpoint settings that you specify in the call, for settings with different names. For example, if you call
    create-endpoint ... --endpoint-settings '{"a":1}' ..., the endpoint has the following endpoint settings: '{"a":1}'.
    If you then call modify-end"""

    gcp_my_sql_settings: Optional[GcpMySqlSettings] = Field(default=UNSET, alias="GcpMySQLSettings")
    timestream_settings: Optional[TimestreamSettings] = Field(default=UNSET, alias="TimestreamSettings")


class ModifyEndpointMessageDict(TypedDict):
    endpoint_arn: str
    endpoint_identifier: NotRequired[str]
    endpoint_type: NotRequired[EndpointTypeOrStr]
    engine_name: NotRequired[str]
    username: NotRequired[str]
    password: NotRequired[str]
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    extra_connection_attributes: NotRequired[str]
    certificate_arn: NotRequired[str]
    ssl_mode: NotRequired[SslModeVariantJbqikvOrStr]
    service_access_role_arn: NotRequired[str]
    external_table_definition: NotRequired[str]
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
    exact_settings: NotRequired[bool]
    gcp_my_sql_settings: NotRequired[GcpMySqlSettingsDict]
    timestream_settings: NotRequired[TimestreamSettingsDict]
