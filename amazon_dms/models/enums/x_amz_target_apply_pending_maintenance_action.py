from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetApplyPendingMaintenanceAction(str, Enum):
    AMAZON_DM_SV20160101_APPLY_PENDING_MAINTENANCE_ACTION = "AmazonDMSv20160101.ApplyPendingMaintenanceAction"

    __str__ = str.__str__


XAmzTargetApplyPendingMaintenanceActionOrStr: TypeAlias = Annotated[
    XAmzTargetApplyPendingMaintenanceAction | str, open_enum_validator(XAmzTargetApplyPendingMaintenanceAction)
]
