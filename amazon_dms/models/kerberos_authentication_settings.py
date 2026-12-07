from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KerberosAuthenticationSettings(SdkBaseModel):
    key_cache_secret_id: Optional[str] = Field(default=UNSET, alias="KeyCacheSecretId")
    """Specifies the ID of the secret that stores the key cache file required for kerberos authentication."""

    key_cache_secret_iam_arn: Optional[str] = Field(default=UNSET, alias="KeyCacheSecretIamArn")
    """Specifies the Amazon Resource Name (ARN) of the IAM role that grants Amazon Web Services DMS access to the secret
    containing key cache file for the kerberos authentication."""

    krb5_file_contents: Optional[str] = Field(default=UNSET, alias="Krb5FileContents")
    """Specifies the contents of krb5 configuration file required for kerberos authentication."""


class KerberosAuthenticationSettingsDict(TypedDict):
    key_cache_secret_id: NotRequired[str]
    key_cache_secret_iam_arn: NotRequired[str]
    krb5_file_contents: NotRequired[str]
