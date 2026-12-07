from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsRequirements(SdkBaseModel):
    engine_edition: Optional[str] = Field(default=UNSET, alias="EngineEdition")
    """The required target Amazon RDS engine edition."""

    instance_vcpu: Optional[float] = Field(default=UNSET, alias="InstanceVcpu")
    """The required number of virtual CPUs (vCPU) on the Amazon RDS DB instance."""

    instance_memory: Optional[float] = Field(default=UNSET, alias="InstanceMemory")
    """The required memory on the Amazon RDS DB instance."""

    storage_size: Optional[int] = Field(default=UNSET, alias="StorageSize")
    """The required Amazon RDS DB instance storage size."""

    storage_iops: Optional[int] = Field(default=UNSET, alias="StorageIops")
    """The required number of I/O operations completed each second (IOPS) on your Amazon RDS DB instance."""

    deployment_option: Optional[str] = Field(default=UNSET, alias="DeploymentOption")
    """The required deployment option for the Amazon RDS DB instance. Valid values include "MULTI_AZ" for Multi-AZ
    deployments and "SINGLE_AZ" for Single-AZ deployments."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The required target Amazon RDS engine version."""


class RdsRequirementsDict(TypedDict):
    engine_edition: NotRequired[str]
    instance_vcpu: NotRequired[float]
    instance_memory: NotRequired[float]
    storage_size: NotRequired[int]
    storage_iops: NotRequired[int]
    deployment_option: NotRequired[str]
    engine_version: NotRequired[str]
