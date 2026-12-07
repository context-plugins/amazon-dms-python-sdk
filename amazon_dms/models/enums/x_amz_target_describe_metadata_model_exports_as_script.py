from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMetadataModelExportsAsScript(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_METADATA_MODEL_EXPORTS_AS_SCRIPT = "AmazonDMSv20160101.DescribeMetadataModelExportsAsScript"

    __str__ = str.__str__


XAmzTargetDescribeMetadataModelExportsAsScriptOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMetadataModelExportsAsScript | str,
    open_enum_validator(XAmzTargetDescribeMetadataModelExportsAsScript),
]
