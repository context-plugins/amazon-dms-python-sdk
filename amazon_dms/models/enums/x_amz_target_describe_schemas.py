from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSchemas(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_SCHEMAS = "AmazonDMSv20160101.DescribeSchemas"

    __str__ = str.__str__


XAmzTargetDescribeSchemasOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSchemas | str, open_enum_validator(XAmzTargetDescribeSchemas)
]
