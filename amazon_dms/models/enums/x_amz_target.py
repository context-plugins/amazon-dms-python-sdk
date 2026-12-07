from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    AMAZON_DM_SV20160101_ADD_TAGS_TO_RESOURCE = "AmazonDMSv20160101.AddTagsToResource"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
