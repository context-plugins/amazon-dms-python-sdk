from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCertificate(str, Enum):
    AMAZON_DM_SV20160101_DELETE_CERTIFICATE = "AmazonDMSv20160101.DeleteCertificate"

    __str__ = str.__str__


XAmzTargetDeleteCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCertificate | str, open_enum_validator(XAmzTargetDeleteCertificate)
]
