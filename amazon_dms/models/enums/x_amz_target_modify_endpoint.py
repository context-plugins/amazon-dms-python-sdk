from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyEndpoint(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_ENDPOINT = "AmazonDMSv20160101.ModifyEndpoint"

    __str__ = str.__str__


XAmzTargetModifyEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetModifyEndpoint | str, open_enum_validator(XAmzTargetModifyEndpoint)
]
