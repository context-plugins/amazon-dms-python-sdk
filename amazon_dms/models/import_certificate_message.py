from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ImportCertificateMessage(SdkBaseModel):
    certificate_identifier: str = Field(alias="CertificateIdentifier")
    """A customer-assigned name for the certificate. Identifiers must begin with a letter and must contain only ASCII
    letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens."""

    certificate_pem: Optional[str] = Field(default=UNSET, alias="CertificatePem")
    """The contents of a .pem file, which contains an X.509 certificate."""

    certificate_wallet: Optional[str] = Field(default=UNSET, alias="CertificateWallet")
    """The location of an imported Oracle Wallet certificate for use with SSL. Provide the name of a .sso file using the
    fileb:// prefix. You can't provide the certificate inline. Example:
    filebase64("${path.root}/rds-ca-2019-root.sso")"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the certificate."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An KMS key identifier that is used to encrypt the certificate. If you don't specify a value for the KmsKeyId
    parameter, then DMS uses your default encryption key. KMS creates the default encryption key for your Amazon Web
    Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web
    Services Region."""


class ImportCertificateMessageDict(TypedDict):
    certificate_identifier: str
    certificate_pem: NotRequired[str]
    certificate_wallet: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    kms_key_id: NotRequired[str]
