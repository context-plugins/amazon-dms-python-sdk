from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTargetSelectionRules(str, Enum):
    AMAZON_DM_SV20160101_GET_TARGET_SELECTION_RULES = "AmazonDMSv20160101.GetTargetSelectionRules"

    __str__ = str.__str__


XAmzTargetGetTargetSelectionRulesOrStr: TypeAlias = Annotated[
    XAmzTargetGetTargetSelectionRules | str, open_enum_validator(XAmzTargetGetTargetSelectionRules)
]
