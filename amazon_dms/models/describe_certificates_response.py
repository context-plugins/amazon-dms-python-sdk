from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class DescribeCertificatesResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token."""

    certificates: Optional[list[Certificate]] = Field(default=UNSET, alias="Certificates")
    """The Secure Sockets Layer (SSL) certificates associated with the replication instance."""


class DescribeCertificatesResponseDict(TypedDict):
    marker: NotRequired[str]
    certificates: NotRequired[list[CertificateDict]]
