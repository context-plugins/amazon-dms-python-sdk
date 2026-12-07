from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyDataProvider(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_DATA_PROVIDER = "AmazonDMSv20160101.ModifyDataProvider"

    __str__ = str.__str__


XAmzTargetModifyDataProviderOrStr: TypeAlias = Annotated[
    XAmzTargetModifyDataProvider | str, open_enum_validator(XAmzTargetModifyDataProvider)
]
