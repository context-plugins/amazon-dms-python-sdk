from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsConfiguration(SdkBaseModel):
    engine_edition: Optional[str] = Field(default=UNSET, alias="EngineEdition")
    """Describes the recommended target Amazon RDS engine edition."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """Describes the recommended target Amazon RDS instance type."""

    instance_vcpu: Optional[float] = Field(default=UNSET, alias="InstanceVcpu")
    """Describes the number of virtual CPUs (vCPU) on the recommended Amazon RDS DB instance that meets your
    requirements."""

    instance_memory: Optional[float] = Field(default=UNSET, alias="InstanceMemory")
    """Describes the memory on the recommended Amazon RDS DB instance that meets your requirements."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Describes the storage type of the recommended Amazon RDS DB instance that meets your requirements. Amazon RDS
    provides three storage types: General Purpose SSD (also known as gp2 and gp3), Provisioned IOPS SSD (also known as
    io1), and magnetic (also known as standard)."""

    storage_size: Optional[int] = Field(default=UNSET, alias="StorageSize")
    """Describes the storage size of the recommended Amazon RDS DB instance that meets your requirements."""

    storage_iops: Optional[int] = Field(default=UNSET, alias="StorageIops")
    """Describes the number of I/O operations completed each second (IOPS) on the recommended Amazon RDS DB instance
    that meets your requirements."""

    deployment_option: Optional[str] = Field(default=UNSET, alias="DeploymentOption")
    """Describes the deployment option for the recommended Amazon RDS DB instance. The deployment options include
    Multi-AZ and Single-AZ deployments. Valid values include "MULTI_AZ" and "SINGLE_AZ"."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Describes the recommended target Amazon RDS engine version."""


class RdsConfigurationDict(TypedDict):
    engine_edition: NotRequired[str]
    instance_type: NotRequired[str]
    instance_vcpu: NotRequired[float]
    instance_memory: NotRequired[float]
    storage_type: NotRequired[str]
    storage_size: NotRequired[int]
    storage_iops: NotRequired[int]
    deployment_option: NotRequired[str]
    engine_version: NotRequired[str]
