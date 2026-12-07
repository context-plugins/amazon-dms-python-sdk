from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMetadataModelCreations(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_CREATIONS = "AmazonDMSv20160101.DescribeMetadataModelCreations"

    __str__ = str.__str__


XAmzTargetDescribeMetadataModelCreationsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMetadataModelCreations | str, open_enum_validator(XAmzTargetDescribeMetadataModelCreations)
]
