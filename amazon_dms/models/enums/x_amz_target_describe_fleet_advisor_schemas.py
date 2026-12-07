from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetAdvisorSchemas(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_SCHEMAS = "AmazonDMSv20160101.DescribeFleetAdvisorSchemas"

    __str__ = str.__str__


XAmzTargetDescribeFleetAdvisorSchemasOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetAdvisorSchemas | str, open_enum_validator(XAmzTargetDescribeFleetAdvisorSchemas)
]
