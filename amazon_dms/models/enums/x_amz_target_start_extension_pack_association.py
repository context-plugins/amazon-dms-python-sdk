from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartExtensionPackAssociation(str, Enum):
    AMAZON_DM_SV20160101_START_EXTENSION_PACK_ASSOCIATION = "AmazonDMSv20160101.StartExtensionPackAssociation"

    __str__ = str.__str__


XAmzTargetStartExtensionPackAssociationOrStr: TypeAlias = Annotated[
    XAmzTargetStartExtensionPackAssociation | str, open_enum_validator(XAmzTargetStartExtensionPackAssociation)
]
