from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRecommendationLimitations(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_RECOMMENDATION_LIMITATIONS = "AmazonDMSv20160101.DescribeRecommendationLimitations"

    __str__ = str.__str__


XAmzTargetDescribeRecommendationLimitationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRecommendationLimitations | str, open_enum_validator(XAmzTargetDescribeRecommendationLimitations)
]
