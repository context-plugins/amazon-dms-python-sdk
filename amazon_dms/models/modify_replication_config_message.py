from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_config import ComputeConfig, ComputeConfigDict
from .enums.replication_type_modify_replication_config_message import ReplicationTypeModifyReplicationConfigMessageOrStr


class ModifyReplicationConfigMessage(SdkBaseModel):
    replication_config_arn: str = Field(alias="ReplicationConfigArn")
    """The Amazon Resource Name of the replication to modify."""

    replication_config_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationConfigIdentifier")
    """The new replication config to apply to the replication."""

    replication_type: Optional[ReplicationTypeModifyReplicationConfigMessageOrStr] = Field(
        default=UNSET, alias="ReplicationType"
    )
    """The type of replication."""

    table_mappings: Optional[str] = Field(default=UNSET, alias="TableMappings")
    """Table mappings specified in the replication."""

    replication_settings: Optional[str] = Field(default=UNSET, alias="ReplicationSettings")
    """The settings for the replication."""

    supplemental_settings: Optional[str] = Field(default=UNSET, alias="SupplementalSettings")
    """Additional settings for the replication."""

    compute_config: Optional[ComputeConfig] = Field(default=UNSET, alias="ComputeConfig")
    source_endpoint_arn: Optional[str] = Field(default=UNSET, alias="SourceEndpointArn")
    """The Amazon Resource Name (ARN) of the source endpoint for this DMS serverless replication configuration."""

    target_endpoint_arn: Optional[str] = Field(default=UNSET, alias="TargetEndpointArn")
    """The Amazon Resource Name (ARN) of the target endpoint for this DMS serverless replication configuration."""


class ModifyReplicationConfigMessageDict(TypedDict):
    replication_config_arn: str
    replication_config_identifier: NotRequired[str]
    replication_type: NotRequired[ReplicationTypeModifyReplicationConfigMessageOrStr]
    table_mappings: NotRequired[str]
    replication_settings: NotRequired[str]
    supplemental_settings: NotRequired[str]
    compute_config: NotRequired[ComputeConfigDict]
    source_endpoint_arn: NotRequired[str]
    target_endpoint_arn: NotRequired[str]
