from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeInstanceProfiles(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_INSTANCE_PROFILES = "AmazonDMSv20160101.DescribeInstanceProfiles"

    __str__ = str.__str__


XAmzTargetDescribeInstanceProfilesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeInstanceProfiles | str, open_enum_validator(XAmzTargetDescribeInstanceProfiles)
]
