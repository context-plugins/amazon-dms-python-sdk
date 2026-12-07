from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CannedAclForObjects(str, Enum):
    """A value that enables DMS to specify a predefined (canned) access control list for objects created in an Amazon S3
    bucket as .csv or .parquet files. For more information about Amazon S3 canned ACLs, see Canned ACL in the Amazon S3
    Developer Guide. The default value is NONE. Valid values include NONE, PRIVATE, PUBLIC_READ, PUBLIC_READ_WRITE,
    AUTHENTICATED_READ, AWS_EXEC_READ, BUCKET_OWNER_READ, and BUCKET_OWNER_FULL_CONTROL."""

    NONE = "none"
    PRIVATE = "private"
    PUBLIC_READ = "public-read"
    PUBLIC_READ_WRITE = "public-read-write"
    AUTHENTICATED_READ = "authenticated-read"
    AWS_EXEC_READ = "aws-exec-read"
    BUCKET_OWNER_READ = "bucket-owner-read"
    BUCKET_OWNER_FULL_CONTROL = "bucket-owner-full-control"

    __str__ = str.__str__


CannedAclForObjectsOrStr: TypeAlias = Annotated[CannedAclForObjects | str, open_enum_validator(CannedAclForObjects)]
