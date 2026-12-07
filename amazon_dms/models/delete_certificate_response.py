from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class DeleteCertificateResponse(SdkBaseModel):
    certificate: Optional[Certificate] = Field(default=UNSET, alias="Certificate")


class DeleteCertificateResponseDict(TypedDict):
    certificate: NotRequired[CertificateDict]
