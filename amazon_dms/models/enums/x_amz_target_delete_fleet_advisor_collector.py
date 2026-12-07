from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFleetAdvisorCollector(str, Enum):
    AMAZON_DM_SV20160101_DELETE_FLEET_ADVISOR_COLLECTOR = "AmazonDMSv20160101.DeleteFleetAdvisorCollector"

    __str__ = str.__str__


XAmzTargetDeleteFleetAdvisorCollectorOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFleetAdvisorCollector | str, open_enum_validator(XAmzTargetDeleteFleetAdvisorCollector)
]
