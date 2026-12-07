from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCertificateMessage(SdkBaseModel):
    certificate_arn: str = Field(alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the certificate."""


class DeleteCertificateMessageDict(TypedDict):
    certificate_arn: str
