from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePendingMaintenanceActions(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_PENDING_MAINTENANCE_ACTIONS = "AmazonDMSv20160101.DescribePendingMaintenanceActions"

    __str__ = str.__str__


XAmzTargetDescribePendingMaintenanceActionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePendingMaintenanceActions | str, open_enum_validator(XAmzTargetDescribePendingMaintenanceActions)
]
