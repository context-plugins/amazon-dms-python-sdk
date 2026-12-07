from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProvisionData(SdkBaseModel):
    provision_state: Optional[str] = Field(default=UNSET, alias="ProvisionState")
    """The current provisioning state"""

    provisioned_capacity_units: Optional[int] = Field(default=UNSET, alias="ProvisionedCapacityUnits")
    """The number of capacity units the replication is using."""

    date_provisioned: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DateProvisioned")
    """The timestamp when DMS provisioned replication resources."""

    is_new_provisioning_available: Optional[bool] = Field(default=UNSET, alias="IsNewProvisioningAvailable")
    """Whether the new provisioning is available to the replication."""

    date_new_provisioning_data_available: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="DateNewProvisioningDataAvailable"
    )
    """The timestamp when provisioning became available."""

    reason_for_new_provisioning_data: Optional[str] = Field(default=UNSET, alias="ReasonForNewProvisioningData")
    """A message describing the reason that DMS provisioned new resources for the serverless replication."""


class ProvisionDataDict(TypedDict):
    provision_state: NotRequired[str]
    provisioned_capacity_units: NotRequired[int]
    date_provisioned: NotRequired[RFC3339DateTime]
    is_new_provisioning_available: NotRequired[bool]
    date_new_provisioning_data_available: NotRequired[RFC3339DateTime]
    reason_for_new_provisioning_data: NotRequired[str]
