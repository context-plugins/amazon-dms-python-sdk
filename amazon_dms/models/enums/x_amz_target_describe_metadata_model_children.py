from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMetadataModelChildren(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CHILDREN = "AmazonDMSv20160101.DescribeMetadataModelChildren"

    __str__ = str.__str__


XAmzTargetDescribeMetadataModelChildrenOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMetadataModelChildren | str, open_enum_validator(XAmzTargetDescribeMetadataModelChildren)
]
