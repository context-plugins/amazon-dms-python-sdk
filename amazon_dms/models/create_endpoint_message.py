from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dms_transfer_settings import DmsTransferSettings, DmsTransferSettingsDict
from .doc_db_settings import DocDbSettings, DocDbSettingsDict
from .dynamo_db_settings import DynamoDbSettings, DynamoDbSettingsDict
from .elasticsearch_settings import ElasticsearchSettings, ElasticsearchSettingsDict
from .enums.endpoint_type import EndpointTypeOrStr
from .enums.ssl_mode import SslModeOrStr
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
from .tag_model import TagModel, TagModelDict
from .timestream_settings import TimestreamSettings, TimestreamSettingsDict


class CreateEndpointMessage(SdkBaseModel):
    endpoint_identifier: str = Field(alias="EndpointIdentifier")
    """The database endpoint identifier. Identifiers must begin with a letter and must contain only ASCII letters,
    digits, and hyphens. They can't end with a hyphen, or contain two consecutive hyphens."""

    endpoint_type: EndpointTypeOrStr = Field(alias="EndpointType")
    """The type of endpoint. Valid values are source and target."""

    engine_name: str = Field(alias="EngineName")
    """The type of engine for the endpoint. Valid values, depending on the EndpointType value, include "mysql",
    "oracle", "postgres", "mariadb", "aurora", "aurora-postgresql", "opensearch", "redshift", "s3", "db2", "db2-zos",
    "azuredb", "sybase", "dynamodb", "mongodb", "kinesis", "kafka", "elasticsearch", "docdb", "sqlserver", "neptune",
    "babelfish", redshift-serverless, aurora-serverless, aurora-postgresql-serverless, gcp-mysql,
    azure-sql-managed-instance, redis, dms-transfer."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name to be used to log in to the endpoint database."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password to be used to log in to the endpoint database."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the server where the endpoint database resides."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port used by the endpoint database."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The name of the endpoint database. For a MySQL source or target endpoint, do not specify DatabaseName. To migrate
    to a specific database, use this setting and targetDbType."""

    extra_connection_attributes: Optional[str] = Field(default=UNSET, alias="ExtraConnectionAttributes")
    """Additional attributes associated with the connection. Each attribute is specified as a name-value pair associated
    by an equal sign (=). Multiple attributes are separated by a semicolon (;) with no additional white space. For
    information on the attributes available for connecting your source or target endpoint, see Working with DMS
    Endpoints in the Database Migration Service User Guide."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An KMS key identifier that is used to encrypt the connection parameters for the endpoint. If you don't specify a
    value for the KmsKeyId parameter, then DMS uses your default encryption key. KMS creates the default encryption key
    for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for
    each Amazon Web Services Region."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more tags to be assigned to the endpoint."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) for the certificate."""

    ssl_mode: Optional[SslModeOrStr] = Field(default=UNSET, alias="SslMode")
    """The Secure Sockets Layer (SSL) mode to use for the SSL connection. The default is none"""

    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) for the service access role that you want to use to create the endpoint. The role
    must allow the iam:PassRole action."""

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
    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """A friendly name for the resource identifier at the end of the EndpointArn response parameter that is returned in
    the created Endpoint object. The value for this parameter can have up to 31 characters. It can contain only ASCII
    letters, digits, and hyphen ('-'). Also, it can't end with a hyphen or contain two consecutive hyphens, and can only
    begin with a letter, such as Example-App-ARN1. For example, this value might result in the EndpointArn value
    arn:aws:dms:eu-west-1:012345678901:rep:Example-App-ARN1. If you don't specify a ResourceIdentifier value, DMS
    generates a default identifier value"""

    doc_db_settings: Optional[DocDbSettings] = Field(default=UNSET, alias="DocDbSettings")
    redis_settings: Optional[RedisSettings] = Field(default=UNSET, alias="RedisSettings")
    gcp_my_sql_settings: Optional[GcpMySqlSettings] = Field(default=UNSET, alias="GcpMySQLSettings")
    timestream_settings: Optional[TimestreamSettings] = Field(default=UNSET, alias="TimestreamSettings")


class CreateEndpointMessageDict(TypedDict):
    endpoint_identifier: str
    endpoint_type: EndpointTypeOrStr
    engine_name: str
    username: NotRequired[str]
    password: NotRequired[str]
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    extra_connection_attributes: NotRequired[str]
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    certificate_arn: NotRequired[str]
    ssl_mode: NotRequired[SslModeOrStr]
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
    resource_identifier: NotRequired[str]
    doc_db_settings: NotRequired[DocDbSettingsDict]
    redis_settings: NotRequired[RedisSettingsDict]
    gcp_my_sql_settings: NotRequired[GcpMySqlSettingsDict]
    timestream_settings: NotRequired[TimestreamSettingsDict]
