from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExtensionPackAssociations(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_EXTENSION_PACK_ASSOCIATIONS = "AmazonDMSv20160101.DescribeExtensionPackAssociations"

    __str__ = str.__str__


XAmzTargetDescribeExtensionPackAssociationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExtensionPackAssociations | str, open_enum_validator(XAmzTargetDescribeExtensionPackAssociations)
]
