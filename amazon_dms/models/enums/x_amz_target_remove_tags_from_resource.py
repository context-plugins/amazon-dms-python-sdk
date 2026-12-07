from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTagsFromResource(str, Enum):
    AMAZON_DM_SV20160101_REMOVE_TAGS_FROM_RESOURCE = "AmazonDMSv20160101.RemoveTagsFromResource"

    __str__ = str.__str__


XAmzTargetRemoveTagsFromResourceOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveTagsFromResource | str, open_enum_validator(XAmzTargetRemoveTagsFromResource)
]
