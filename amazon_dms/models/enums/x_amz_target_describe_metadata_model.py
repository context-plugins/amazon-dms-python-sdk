from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMetadataModel(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL = "AmazonDMSv20160101.DescribeMetadataModel"

    __str__ = str.__str__


XAmzTargetDescribeMetadataModelOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMetadataModel | str, open_enum_validator(XAmzTargetDescribeMetadataModel)
]
