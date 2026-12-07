from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMetadataModelImports(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_IMPORTS = "AmazonDMSv20160101.DescribeMetadataModelImports"

    __str__ = str.__str__


XAmzTargetDescribeMetadataModelImportsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMetadataModelImports | str, open_enum_validator(XAmzTargetDescribeMetadataModelImports)
]
