from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRefreshSchemas(str, Enum):
    AMAZON_DM_SV20160101_REFRESH_SCHEMAS = "AmazonDMSv20160101.RefreshSchemas"

    __str__ = str.__str__


XAmzTargetRefreshSchemasOrStr: TypeAlias = Annotated[
    XAmzTargetRefreshSchemas | str, open_enum_validator(XAmzTargetRefreshSchemas)
]
