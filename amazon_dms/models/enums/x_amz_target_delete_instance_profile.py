from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInstanceProfile(str, Enum):
    AMAZON_DM_SV20160101_DELETE_INSTANCE_PROFILE = "AmazonDMSv20160101.DeleteInstanceProfile"

    __str__ = str.__str__


XAmzTargetDeleteInstanceProfileOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInstanceProfile | str, open_enum_validator(XAmzTargetDeleteInstanceProfile)
]
