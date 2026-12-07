from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetAdvisorDatabases(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_DATABASES = "AmazonDMSv20160101.DescribeFleetAdvisorDatabases"

    __str__ = str.__str__


XAmzTargetDescribeFleetAdvisorDatabasesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetAdvisorDatabases | str, open_enum_validator(XAmzTargetDescribeFleetAdvisorDatabases)
]
