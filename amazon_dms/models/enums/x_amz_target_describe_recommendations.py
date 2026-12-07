from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRecommendations(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_RECOMMENDATIONS = "AmazonDMSv20160101.DescribeRecommendations"

    __str__ = str.__str__


XAmzTargetDescribeRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRecommendations | str, open_enum_validator(XAmzTargetDescribeRecommendations)
]
