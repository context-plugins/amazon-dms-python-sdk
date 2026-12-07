from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFleetAdvisorCollector(str, Enum):
    AMAZON_DM_SV20160101_CREATE_FLEET_ADVISOR_COLLECTOR = "AmazonDMSv20160101.CreateFleetAdvisorCollector"

    __str__ = str.__str__


XAmzTargetCreateFleetAdvisorCollectorOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFleetAdvisorCollector | str, open_enum_validator(XAmzTargetCreateFleetAdvisorCollector)
]
