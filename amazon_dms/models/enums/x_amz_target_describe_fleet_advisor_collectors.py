from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetAdvisorCollectors(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_COLLECTORS = "AmazonDMSv20160101.DescribeFleetAdvisorCollectors"

    __str__ = str.__str__


XAmzTargetDescribeFleetAdvisorCollectorsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetAdvisorCollectors | str, open_enum_validator(XAmzTargetDescribeFleetAdvisorCollectors)
]
