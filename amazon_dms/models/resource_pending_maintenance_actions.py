from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pending_maintenance_action import PendingMaintenanceAction, PendingMaintenanceActionDict


class ResourcePendingMaintenanceActions(SdkBaseModel):
    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """The Amazon Resource Name (ARN) of the DMS resource that the pending maintenance action applies to. For
    information about creating an ARN, see Constructing an Amazon Resource Name (ARN) for DMS in the DMS
    documentation."""

    pending_maintenance_action_details: Optional[list[PendingMaintenanceAction]] = Field(
        default=UNSET, alias="PendingMaintenanceActionDetails"
    )
    """Detailed information about the pending maintenance action."""


class ResourcePendingMaintenanceActionsDict(TypedDict):
    resource_identifier: NotRequired[str]
    pending_maintenance_action_details: NotRequired[list[PendingMaintenanceActionDict]]
