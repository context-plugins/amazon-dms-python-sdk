from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .compute_config import ComputeConfig, ComputeConfigDict
from .enums.replication_type_replication_config import ReplicationTypeReplicationConfigOrStr


class ReplicationConfig(SdkBaseModel):
    replication_config_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationConfigIdentifier")
    """The identifier for the ReplicationConfig associated with the replication."""

    replication_config_arn: Optional[str] = Field(default=UNSET, alias="ReplicationConfigArn")
    """The Amazon Resource Name (ARN) of this DMS Serverless replication configuration."""

    source_endpoint_arn: Optional[str] = Field(default=UNSET, alias="SourceEndpointArn")
    """The Amazon Resource Name (ARN) of the source endpoint for this DMS serverless replication configuration."""

    target_endpoint_arn: Optional[str] = Field(default=UNSET, alias="TargetEndpointArn")
    """The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration."""

    replication_type: Optional[ReplicationTypeReplicationConfigOrStr] = Field(default=UNSET, alias="ReplicationType")
    """The type of the replication."""

    compute_config: Optional[ComputeConfig] = Field(default=UNSET, alias="ComputeConfig")
    replication_settings: Optional[str] = Field(default=UNSET, alias="ReplicationSettings")
    """Configuration parameters for an DMS serverless replication."""

    supplemental_settings: Optional[str] = Field(default=UNSET, alias="SupplementalSettings")
    """Additional parameters for an DMS serverless replication."""

    table_mappings: Optional[str] = Field(default=UNSET, alias="TableMappings")
    """Table mappings specified in the replication."""

    replication_config_create_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ReplicationConfigCreateTime"
    )
    """The time the serverless replication config was created."""

    replication_config_update_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ReplicationConfigUpdateTime"
    )
    """The time the serverless replication config was updated."""

    is_read_only: Optional[bool] = Field(default=UNSET, alias="IsReadOnly")
    """Indicates whether the replication configuration is read-only. When set to true, this replication configuration is
    managed by DMS as part of a zero-ETL integration and cannot be modified or deleted directly. You can only modify or
    delete read-only replication configurations through their associated zero-ETL integration."""


class ReplicationConfigDict(TypedDict):
    replication_config_identifier: NotRequired[str]
    replication_config_arn: NotRequired[str]
    source_endpoint_arn: NotRequired[str]
    target_endpoint_arn: NotRequired[str]
    replication_type: NotRequired[ReplicationTypeReplicationConfigOrStr]
    compute_config: NotRequired[ComputeConfigDict]
    replication_settings: NotRequired[str]
    supplemental_settings: NotRequired[str]
    table_mappings: NotRequired[str]
    replication_config_create_time: NotRequired[RFC3339DateTime]
    replication_config_update_time: NotRequired[RFC3339DateTime]
    is_read_only: NotRequired[bool]
