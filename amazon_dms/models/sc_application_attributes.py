from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScApplicationAttributes(SdkBaseModel):
    s3_bucket_path: Optional[str] = Field(default=UNSET, alias="S3BucketPath")
    """The path for the Amazon S3 bucket that the application uses for exporting assessment reports."""

    s3_bucket_role_arn: Optional[str] = Field(default=UNSET, alias="S3BucketRoleArn")
    """The ARN for the role the application uses to access its Amazon S3 bucket."""


class ScApplicationAttributesDict(TypedDict):
    s3_bucket_path: NotRequired[str]
    s3_bucket_role_arn: NotRequired[str]
