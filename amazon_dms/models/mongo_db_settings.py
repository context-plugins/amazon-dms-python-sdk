from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_mechanism import AuthMechanismOrStr
from .enums.auth_type import AuthTypeOrStr
from .enums.nesting_level import NestingLevelOrStr


class MongoDbSettings(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name you use to access the MongoDB source endpoint."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password for the user account you use to access the MongoDB source endpoint."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the server on the MongoDB source endpoint. For MongoDB Atlas, provide the server name for any of the
    servers in the replication set."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the MongoDB source endpoint."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the MongoDB source endpoint."""

    auth_type: Optional[AuthTypeOrStr] = Field(default=UNSET, alias="AuthType")
    """The authentication type you use to access the MongoDB source endpoint. When when set to "no", user name and
    password parameters are not used and can be empty."""

    auth_mechanism: Optional[AuthMechanismOrStr] = Field(default=UNSET, alias="AuthMechanism")
    """The authentication mechanism you use to access the MongoDB source endpoint. For the default value, in MongoDB
    version 2.x, "default" is "mongodb_cr". For MongoDB version 3.x or later, "default" is "scram_sha_1". This setting
    isn't used when AuthType is set to "no"."""

    nesting_level: Optional[NestingLevelOrStr] = Field(default=UNSET, alias="NestingLevel")
    """Specifies either document or table mode. Default value is "none". Specify "none" to use document mode. Specify
    "one" to use table mode."""

    extract_doc_id: Optional[str] = Field(default=UNSET, alias="ExtractDocId")
    """Specifies whether the document ID is added to the target table. Use this setting when NestingLevel is set to
    "none". Set ExtractDocId to "true" when using multi-document transactions with CDC. Default value is "false"."""

    docs_to_investigate: Optional[str] = Field(default=UNSET, alias="DocsToInvestigate")
    """Indicates the number of documents to preview to determine the document organization. Use this setting when
    NestingLevel is set to "one". Must be a positive value greater than 0. Default value is 1000."""

    auth_source: Optional[str] = Field(default=UNSET, alias="AuthSource")
    """The MongoDB database name. This setting isn't used when AuthType is set to "no". The default is "admin"."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The KMS key identifier that is used to encrypt the content on the replication instance. If you don't specify a
    value for the KmsKeyId parameter, then DMS uses your default encryption key. KMS creates the default encryption key
    for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for
    each Amazon Web Services Region."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the
    MongoDB endpoint. You can specify one of two sets of values for these permissions. You can specify the values for
    this setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName,
    and Port. You can't specify both. For more"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the MongoDB endpoint
    connection details."""

    use_update_look_up: Optional[bool] = Field(default=UNSET, alias="UseUpdateLookUp")
    """If true, DMS retrieves the entire document from the MongoDB source during migration. This may cause a migration
    failure if the server response exceeds bandwidth limits. To fetch only updates and deletes during migration, set
    this parameter to false."""

    replicate_shard_collections: Optional[bool] = Field(default=UNSET, alias="ReplicateShardCollections")
    """If true, DMS replicates data to shard collections. DMS only uses this setting if the target endpoint is a
    DocumentDB elastic cluster. When this setting is true, note the following: You must set TargetTablePrepMode to
    nothing. DMS automatically sets useUpdateLookup to false."""


class MongoDbSettingsDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    auth_type: NotRequired[AuthTypeOrStr]
    auth_mechanism: NotRequired[AuthMechanismOrStr]
    nesting_level: NotRequired[NestingLevelOrStr]
    extract_doc_id: NotRequired[str]
    docs_to_investigate: NotRequired[str]
    auth_source: NotRequired[str]
    kms_key_id: NotRequired[str]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
    use_update_look_up: NotRequired[bool]
    replicate_shard_collections: NotRequired[bool]
