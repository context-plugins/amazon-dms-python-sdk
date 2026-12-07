from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFleetAdvisorCollectorRequest(SdkBaseModel):
    collector_name: str = Field(alias="CollectorName")
    """The name of your Fleet Advisor collector (for example, sample-collector)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A summary description of your Fleet Advisor collector."""

    service_access_role_arn: str = Field(alias="ServiceAccessRoleArn")
    """The IAM role that grants permissions to access the specified Amazon S3 bucket."""

    s3_bucket_name: str = Field(alias="S3BucketName")
    """The Amazon S3 bucket that the Fleet Advisor collector uses to store inventory metadata."""


class CreateFleetAdvisorCollectorRequestDict(TypedDict):
    collector_name: str
    description: NotRequired[str]
    service_access_role_arn: str
    s3_bucket_name: str
