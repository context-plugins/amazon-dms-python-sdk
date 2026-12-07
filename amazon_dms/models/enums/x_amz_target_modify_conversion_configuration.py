from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyConversionConfiguration(str, Enum):
    AMAZON_DM_SV20160101_MODIFY_CONVERSION_CONFIGURATION = "AmazonDMSv20160101.ModifyConversionConfiguration"

    __str__ = str.__str__


XAmzTargetModifyConversionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetModifyConversionConfiguration | str, open_enum_validator(XAmzTargetModifyConversionConfiguration)
]
