from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchStartRecommendations(str, Enum):
    AMAZON_DM_SV20160101_BATCH_START_RECOMMENDATIONS = "AmazonDMSv20160101.BatchStartRecommendations"

    __str__ = str.__str__


XAmzTargetBatchStartRecommendationsOrStr: TypeAlias = Annotated[
    XAmzTargetBatchStartRecommendations | str, open_enum_validator(XAmzTargetBatchStartRecommendations)
]
