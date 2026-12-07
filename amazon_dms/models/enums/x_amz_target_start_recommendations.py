from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartRecommendations(str, Enum):
    AMAZON_DM_SV20160101_START_RECOMMENDATIONS = "AmazonDMSv20160101.StartRecommendations"

    __str__ = str.__str__


XAmzTargetStartRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetStartRecommendations | str, open_enum_validator(XAmzTargetStartRecommendations)
]
