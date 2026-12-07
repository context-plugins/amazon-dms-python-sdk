from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFleetAdvisorSchemaObjectSummary(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_FLEET_ADVISOR_SCHEMA_OBJECT_SUMMARY = "AmazonDMSv20160101.DescribeFleetAdvisorSchemaObjectSummary"

    __str__ = str.__str__


XAmzTargetDescribeFleetAdvisorSchemaObjectSummaryOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFleetAdvisorSchemaObjectSummary | str,
    open_enum_validator(XAmzTargetDescribeFleetAdvisorSchemaObjectSummary),
]
