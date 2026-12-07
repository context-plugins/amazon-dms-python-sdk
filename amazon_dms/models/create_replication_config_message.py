from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_config import ComputeConfig, ComputeConfigDict
from .enums.replication_type_aws_database_migration_service_replication_config_api import (
    ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class CreateReplicationConfigMessage(SdkBaseModel):
    replication_config_identifier: str = Field(alias="ReplicationConfigIdentifier")
    """A unique identifier that you want to use to create a ReplicationConfigArn that is returned as part of the output
    from this action. You can then pass this output ReplicationConfigArn as the value of the ReplicationConfigArn option
    for other actions to identify both DMS Serverless replications and replication configurations that you want those
    actions to operate on. For some actions, you can also use either this unique identifier or a corresponding ARN in
    action filters to identify the specific replication and replication configuration to operate on."""

    source_endpoint_arn: str = Field(alias="SourceEndpointArn")
    """The Amazon Resource Name (ARN) of the source endpoint for this DMS Serverless replication configuration."""

    target_endpoint_arn: str = Field(alias="TargetEndpointArn")
    """The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration."""

    compute_config: ComputeConfig = Field(alias="ComputeConfig")
    replication_type: ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApiOrStr = Field(
        alias="ReplicationType"
    )
    """The type of DMS Serverless replication to provision using this replication configuration. Possible values:
    "full-load" "cdc" "full-load-and-cdc"
    """

    table_mappings: str = Field(alias="TableMappings")
    """JSON table mappings for DMS Serverless replications that are provisioned using this replication configuration.
    For more information, see Specifying table selection and transformations rules using JSON."""

    replication_settings: Optional[str] = Field(default=UNSET, alias="ReplicationSettings")
    """Optional JSON settings for DMS Serverless replications that are provisioned using this replication configuration.
    For example, see Change processing tuning settings."""

    supplemental_settings: Optional[str] = Field(default=UNSET, alias="SupplementalSettings")
    """Optional JSON settings for specifying supplemental data. For more information, see Specifying supplemental data
    for task settings."""

    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """Optional unique value or name that you set for a given resource that can be used to construct an Amazon Resource
    Name (ARN) for that resource. For more information, see Fine-grained access control using resource names and
    tags."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """One or more optional tags associated with resources used by the DMS Serverless replication. For more information,
    see Tagging resources in Database Migration Service."""


class CreateReplicationConfigMessageDict(TypedDict):
    replication_config_identifier: str
    source_endpoint_arn: str
    target_endpoint_arn: str
    compute_config: ComputeConfigDict
    replication_type: ReplicationTypeAwsDatabaseMigrationServiceReplicationConfigApiOrStr
    table_mappings: str
    replication_settings: NotRequired[str]
    supplemental_settings: NotRequired[str]
    resource_identifier: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
