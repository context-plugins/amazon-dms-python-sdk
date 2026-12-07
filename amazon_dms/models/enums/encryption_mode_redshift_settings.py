from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionModeRedshiftSettings(str, Enum):
    """The type of server-side encryption that you want to use for your data. This encryption type is part of the
    endpoint settings or the extra connections attributes for Amazon S3. You can choose either SSE_S3 (the default) or
    SSE_KMS. For the ModifyEndpoint operation, you can change the existing value of the EncryptionMode parameter from
    SSE_KMS to SSE_S3. But you can’t change the existing value from SSE_S3 to SSE_KMS. To use SSE_S3, create an Identity
    and Access Management (IAM) role with a policy that allows "arn:aws:s3:::*" to use the following actions:
    "s3:PutObject", "s3:ListBucket"
    """

    SSE_S3 = "sse-s3"
    SSE_KMS = "sse-kms"

    __str__ = str.__str__


EncryptionModeRedshiftSettingsOrStr: TypeAlias = Annotated[
    EncryptionModeRedshiftSettings | str, open_enum_validator(EncryptionModeRedshiftSettings)
]
