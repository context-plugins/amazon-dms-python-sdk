from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMetadataModelExportsToTarget(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_EXPORTS_TO_TARGET = "AmazonDMSv20160101.DescribeMetadataModelExportsToTarget"

    __str__ = str.__str__


XAmzTargetDescribeMetadataModelExportsToTargetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMetadataModelExportsToTarget | str,
    open_enum_validator(XAmzTargetDescribeMetadataModelExportsToTarget),
]
