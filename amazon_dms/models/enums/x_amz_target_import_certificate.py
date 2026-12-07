from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetImportCertificate(str, Enum):
    AMAZON_DM_SV20160101_IMPORT_CERTIFICATE = "AmazonDMSv20160101.ImportCertificate"

    __str__ = str.__str__


XAmzTargetImportCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetImportCertificate | str, open_enum_validator(XAmzTargetImportCertificate)
]
