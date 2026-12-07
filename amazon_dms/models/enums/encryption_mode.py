from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionMode(str, Enum):
    """The type of server-side encryption that you want to use for your data. This encryption type is part of the
    endpoint settings or the extra connections attributes for Amazon S3. You can choose either SSE_S3 (the default) or
    SSE_KMS. For the ModifyEndpoint operation, you can change the existing value of the EncryptionMode parameter from
    SSE_KMS to SSE_S3. But you can’t change the existing value from SSE_S3 to SSE_KMS. To use SSE_S3, you need an
    Identity and Access Management (IAM) role with permission to allow "arn:aws:s3:::dms-*" to use the following
    actions: s3:CreateBucket s3:ListBucket s3:Del"""

    SSE_S3 = "sse-s3"
    SSE_KMS = "sse-kms"

    __str__ = str.__str__


EncryptionModeOrStr: TypeAlias = Annotated[EncryptionMode | str, open_enum_validator(EncryptionMode)]
