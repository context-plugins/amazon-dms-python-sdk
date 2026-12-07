from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nesting_level import NestingLevelOrStr


class DocDbSettings(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name you use to access the DocumentDB source endpoint."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password for the user account you use to access the DocumentDB source endpoint."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name of the server on the DocumentDB source endpoint."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port value for the DocumentDB source endpoint."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The database name on the DocumentDB source endpoint."""

    nesting_level: Optional[NestingLevelOrStr] = Field(default=UNSET, alias="NestingLevel")
    """Specifies either document or table mode. Default value is "none". Specify "none" to use document mode. Specify
    "one" to use table mode."""

    extract_doc_id: Optional[bool] = Field(default=UNSET, alias="ExtractDocId")
    """Specifies whether the document ID is added to the target table. Use this setting when NestingLevel is set to
    "none". Set ExtractDocId to true when using multi-document transactions with CDC. Default value is false."""

    docs_to_investigate: Optional[int] = Field(default=UNSET, alias="DocsToInvestigate")
    """Indicates the number of documents to preview to determine the document organization. Use this setting when
    NestingLevel is set to "one". Must be a positive value greater than 0. Default value is 1000."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The KMS key identifier that is used to encrypt the content on the replication instance. If you don't specify a
    value for the KmsKeyId parameter, then DMS uses your default encryption key. KMS creates the default encryption key
    for your Amazon Web Services account. Your Amazon Web Services account has a different default encryption key for
    each Amazon Web Services Region."""

    secrets_manager_access_role_arn: Optional[str] = Field(default=UNSET, alias="SecretsManagerAccessRoleArn")
    """The full Amazon Resource Name (ARN) of the IAM role that specifies DMS as the trusted entity and grants the
    required permissions to access the value in SecretsManagerSecret. The role must allow the iam:PassRole action.
    SecretsManagerSecret has the value of the Amazon Web Services Secrets Manager secret that allows access to the
    DocumentDB endpoint. You can specify one of two sets of values for these permissions. You can specify the values for
    this setting and SecretsManagerSecretId. Or you can specify clear-text values for UserName, Password, ServerName,
    and Port. You can't specify both. For m"""

    secrets_manager_secret_id: Optional[str] = Field(default=UNSET, alias="SecretsManagerSecretId")
    """The full ARN, partial ARN, or friendly name of the SecretsManagerSecret that contains the DocumentDB endpoint
    connection details."""

    use_update_look_up: Optional[bool] = Field(default=UNSET, alias="UseUpdateLookUp")
    """If true, DMS retrieves the entire document from the DocumentDB source during migration. This may cause a
    migration failure if the server response exceeds bandwidth limits. To fetch only updates and deletes during
    migration, set this parameter to false."""

    replicate_shard_collections: Optional[bool] = Field(default=UNSET, alias="ReplicateShardCollections")
    """If true, DMS replicates data to shard collections. DMS only uses this setting if the target endpoint is a
    DocumentDB elastic cluster. When this setting is true, note the following: You must set TargetTablePrepMode to
    nothing. DMS automatically sets useUpdateLookup to false."""


class DocDbSettingsDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    server_name: NotRequired[str]
    port: NotRequired[int]
    database_name: NotRequired[str]
    nesting_level: NotRequired[NestingLevelOrStr]
    extract_doc_id: NotRequired[bool]
    docs_to_investigate: NotRequired[int]
    kms_key_id: NotRequired[str]
    secrets_manager_access_role_arn: NotRequired[str]
    secrets_manager_secret_id: NotRequired[str]
    use_update_look_up: NotRequired[bool]
    replicate_shard_collections: NotRequired[bool]
