from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeCertificates(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_CERTIFICATES = "AmazonDMSv20160101.DescribeCertificates"

    __str__ = str.__str__


XAmzTargetDescribeCertificatesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeCertificates | str, open_enum_validator(XAmzTargetDescribeCertificates)
]
