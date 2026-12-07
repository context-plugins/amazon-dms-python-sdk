from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEngineVersions(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_ENGINE_VERSIONS = "AmazonDMSv20160101.DescribeEngineVersions"

    __str__ = str.__str__


XAmzTargetDescribeEngineVersionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEngineVersions | str, open_enum_validator(XAmzTargetDescribeEngineVersions)
]
