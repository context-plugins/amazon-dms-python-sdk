from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyInstanceProfile(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_INSTANCE_PROFILE = "AmazonDMSv20160101.ModifyInstanceProfile"

    __str__ = str.__str__


XAmzTargetModifyInstanceProfileOrStr: TypeAlias = Annotated[
    XAmzTargetModifyInstanceProfile | str, open_enum_validator(XAmzTargetModifyInstanceProfile)
]
