from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDataProvider(str, Enum):
    AMAZON_DM_SV20160101_DELETE_DATA_PROVIDER = "AmazonDMSv20160101.DeleteDataProvider"

    __str__ = str.__str__


XAmzTargetDeleteDataProviderOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDataProvider | str, open_enum_validator(XAmzTargetDeleteDataProvider)
]
