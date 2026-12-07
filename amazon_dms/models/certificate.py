from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Certificate(SdkBaseModel):
    certificate_identifier: Optional[str] = Field(default=UNSET, alias="CertificateIdentifier")
    """A customer-assigned name for the certificate. Identifiers must begin with a letter and must contain only ASCII
    letters, digits, and hyphens. They can't end with a hyphen or contain two consecutive hyphens."""

    certificate_creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CertificateCreationDate")
    """The date that the certificate was created."""

    certificate_pem: Optional[str] = Field(default=UNSET, alias="CertificatePem")
    """The contents of a .pem file, which contains an X.509 certificate."""

    certificate_wallet: Optional[str] = Field(default=UNSET, alias="CertificateWallet")
    """The location of an imported Oracle Wallet certificate for use with SSL. Example:
    filebase64("${path.root}/rds-ca-2019-root.sso")"""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) for the certificate."""

    certificate_owner: Optional[str] = Field(default=UNSET, alias="CertificateOwner")
    """The owner of the certificate."""

    valid_from_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidFromDate")
    """The beginning date that the certificate is valid."""

    valid_to_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidToDate")
    """The final date that the certificate is valid."""

    signing_algorithm: Optional[str] = Field(default=UNSET, alias="SigningAlgorithm")
    """The signing algorithm for the certificate."""

    key_length: Optional[int] = Field(default=UNSET, alias="KeyLength")
    """The key length of the cryptographic algorithm being used."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An KMS key identifier that is used to encrypt the certificate. If you don't specify a value for the KmsKeyId
    parameter, then DMS uses your default encryption key. KMS creates the default encryption key for your Amazon Web
    Services account. Your Amazon Web Services account has a different default encryption key for each Amazon Web
    Services Region."""


class CertificateDict(TypedDict):
    certificate_identifier: NotRequired[str]
    certificate_creation_date: NotRequired[RFC3339DateTime]
    certificate_pem: NotRequired[str]
    certificate_wallet: NotRequired[str]
    certificate_arn: NotRequired[str]
    certificate_owner: NotRequired[str]
    valid_from_date: NotRequired[RFC3339DateTime]
    valid_to_date: NotRequired[RFC3339DateTime]
    signing_algorithm: NotRequired[str]
    key_length: NotRequired[int]
    kms_key_id: NotRequired[str]
