from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRefreshSchemasStatus(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REFRESH_SCHEMAS_STATUS = "AmazonDMSv20160101.DescribeRefreshSchemasStatus"

    __str__ = str.__str__


XAmzTargetDescribeRefreshSchemasStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRefreshSchemasStatus | str, open_enum_validator(XAmzTargetDescribeRefreshSchemasStatus)
]
