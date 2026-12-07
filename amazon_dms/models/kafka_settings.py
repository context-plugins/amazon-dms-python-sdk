from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_format import MessageFormatOrStr
from .enums.sasl_mechanism import SaslMechanismOrStr
from .enums.security_protocol import SecurityProtocolOrStr
from .enums.ssl_endpoint_identification_algorithm import SslEndpointIdentificationAlgorithmOrStr


class KafkaSettings(SdkBaseModel):
    broker: Optional[str] = Field(default=UNSET, alias="Broker")
    """A comma-separated list of one or more broker locations in your Kafka cluster that host your Kafka instance.
    Specify each broker location in the form broker-hostname-or-ip:port . For example,
    "ec2-12-345-678-901.compute-1.amazonaws.com:2345". For more information and examples of specifying a list of broker
    locations, see Using Apache Kafka as a target for Database Migration Service in the Database Migration Service User
    Guide."""

    topic: Optional[str] = Field(default=UNSET, alias="Topic")
    """The topic to which you migrate the data. If you don't specify a topic, DMS specifies "kafka-default-topic" as the
    migration topic."""

    message_format: Optional[MessageFormatOrStr] = Field(default=UNSET, alias="MessageFormat")
    """The output format for the records created on the endpoint. The message format is JSON (default) or
    JSON_UNFORMATTED (a single line with no tab)."""

    include_transaction_details: Optional[bool] = Field(default=UNSET, alias="IncludeTransactionDetails")
    """Provides detailed transaction information from the source database. This information includes a commit timestamp,
    a log position, and values for transaction_id, previous transaction_id, and transaction_record_id (the record offset
    within a transaction). The default is false."""

    include_partition_value: Optional[bool] = Field(default=UNSET, alias="IncludePartitionValue")
    """Shows the partition value within the Kafka message output unless the partition type is schema-table-type. The
    default is false."""

    partition_include_schema_table: Optional[bool] = Field(default=UNSET, alias="PartitionIncludeSchemaTable")
    """Prefixes schema and table names to partition values, when the partition type is primary-key-type. Doing this
    increases data distribution among Kafka partitions. For example, suppose that a SysBench schema has thousands of
    tables and each table has only limited range for a primary key. In this case, the same primary key is sent from
    thousands of tables to the same partition, which causes throttling. The default is false."""

    include_table_alter_operations: Optional[bool] = Field(default=UNSET, alias="IncludeTableAlterOperations")
    """Includes any data definition language (DDL) operations that change the table in the control data, such as
    rename-table, drop-table, add-column, drop-column, and rename-column. The default is false."""

    include_control_details: Optional[bool] = Field(default=UNSET, alias="IncludeControlDetails")
    """Shows detailed control information for table definition, column definition, and table and column changes in the
    Kafka message output. The default is false."""

    message_max_bytes: Optional[int] = Field(default=UNSET, alias="MessageMaxBytes")
    """The maximum size in bytes for records created on the endpoint The default is 1,000,000."""

    include_null_and_empty: Optional[bool] = Field(default=UNSET, alias="IncludeNullAndEmpty")
    """Include NULL and empty columns for records migrated to the endpoint. The default is false."""

    security_protocol: Optional[SecurityProtocolOrStr] = Field(default=UNSET, alias="SecurityProtocol")
    """Set secure connection to a Kafka target endpoint using Transport Layer Security (TLS). Options include
    ssl-encryption, ssl-authentication, and sasl-ssl. sasl-ssl requires SaslUsername and SaslPassword."""

    ssl_client_certificate_arn: Optional[str] = Field(default=UNSET, alias="SslClientCertificateArn")
    """The Amazon Resource Name (ARN) of the client certificate used to securely connect to a Kafka target endpoint."""

    ssl_client_key_arn: Optional[str] = Field(default=UNSET, alias="SslClientKeyArn")
    """The Amazon Resource Name (ARN) for the client private key used to securely connect to a Kafka target endpoint."""

    ssl_client_key_password: Optional[str] = Field(default=UNSET, alias="SslClientKeyPassword")
    """The password for the client private key used to securely connect to a Kafka target endpoint."""

    ssl_ca_certificate_arn: Optional[str] = Field(default=UNSET, alias="SslCaCertificateArn")
    """The Amazon Resource Name (ARN) for the private certificate authority (CA) cert that DMS uses to securely connect
    to your Kafka target endpoint."""

    sasl_username: Optional[str] = Field(default=UNSET, alias="SaslUsername")
    """The secure user name you created when you first set up your MSK cluster to validate a client identity and make an
    encrypted connection between server and client using SASL-SSL authentication."""

    sasl_password: Optional[str] = Field(default=UNSET, alias="SaslPassword")
    """The secure password you created when you first set up your MSK cluster to validate a client identity and make an
    encrypted connection between server and client using SASL-SSL authentication."""

    no_hex_prefix: Optional[bool] = Field(default=UNSET, alias="NoHexPrefix")
    """Set this optional parameter to true to avoid adding a '0x' prefix to raw data in hexadecimal format. For example,
    by default, DMS adds a '0x' prefix to the LOB column type in hexadecimal format moving from an Oracle source to a
    Kafka target. Use the NoHexPrefix endpoint setting to enable migration of RAW data type columns without adding the
    '0x' prefix."""

    sasl_mechanism: Optional[SaslMechanismOrStr] = Field(default=UNSET, alias="SaslMechanism")
    """For SASL/SSL authentication, DMS supports the SCRAM-SHA-512 mechanism by default. DMS versions 3.5.0 and later
    also support the PLAIN mechanism. To use the PLAIN mechanism, set this parameter to PLAIN."""

    ssl_endpoint_identification_algorithm: Optional[SslEndpointIdentificationAlgorithmOrStr] = Field(
        default=UNSET, alias="SslEndpointIdentificationAlgorithm"
    )
    """Sets hostname verification for the certificate. This setting is supported in DMS version 3.5.1 and later."""

    use_large_integer_value: Optional[bool] = Field(default=UNSET, alias="UseLargeIntegerValue")
    """Specifies using the large integer value with Kafka."""


class KafkaSettingsDict(TypedDict):
    broker: NotRequired[str]
    topic: NotRequired[str]
    message_format: NotRequired[MessageFormatOrStr]
    include_transaction_details: NotRequired[bool]
    include_partition_value: NotRequired[bool]
    partition_include_schema_table: NotRequired[bool]
    include_table_alter_operations: NotRequired[bool]
    include_control_details: NotRequired[bool]
    message_max_bytes: NotRequired[int]
    include_null_and_empty: NotRequired[bool]
    security_protocol: NotRequired[SecurityProtocolOrStr]
    ssl_client_certificate_arn: NotRequired[str]
    ssl_client_key_arn: NotRequired[str]
    ssl_client_key_password: NotRequired[str]
    ssl_ca_certificate_arn: NotRequired[str]
    sasl_username: NotRequired[str]
    sasl_password: NotRequired[str]
    no_hex_prefix: NotRequired[bool]
    sasl_mechanism: NotRequired[SaslMechanismOrStr]
    ssl_endpoint_identification_algorithm: NotRequired[SslEndpointIdentificationAlgorithmOrStr]
    use_large_integer_value: NotRequired[bool]
