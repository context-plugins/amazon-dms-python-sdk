from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartMetadataModelExportAsScript(str, Enum):
    AMAZON_DM_SV20160101_START_METADATA_MODEL_EXPORT_AS_SCRIPT = "AmazonDMSv20160101.StartMetadataModelExportAsScript"

    __str__ = str.__str__


XAmzTargetStartMetadataModelExportAsScriptOrStr: TypeAlias = Annotated[
    XAmzTargetStartMetadataModelExportAsScript | str, open_enum_validator(XAmzTargetStartMetadataModelExportAsScript)
]
