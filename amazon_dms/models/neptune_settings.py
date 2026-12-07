from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NeptuneSettings(SdkBaseModel):
    service_access_role_arn: Optional[str] = Field(default=UNSET, alias="ServiceAccessRoleArn")
    """The Amazon Resource Name (ARN) of the service role that you created for the Neptune target endpoint. The role
    must allow the iam:PassRole action. For more information, see Creating an IAM Service Role for Accessing Amazon
    Neptune as a Target in the Database Migration Service User Guide."""

    s3_bucket_name: str = Field(alias="S3BucketName")
    """The name of the Amazon S3 bucket where DMS can temporarily store migrated graph data in .csv files before
    bulk-loading it to the Neptune target database. DMS maps the SQL source data to graph data before storing it in
    these .csv files."""

    s3_bucket_folder: str = Field(alias="S3BucketFolder")
    """A folder path where you want DMS to store migrated graph data in the S3 bucket specified by S3BucketName"""

    error_retry_duration: Optional[int] = Field(default=UNSET, alias="ErrorRetryDuration")
    """The number of milliseconds for DMS to wait to retry a bulk-load of migrated graph data to the Neptune target
    database before raising an error. The default is 250."""

    max_file_size: Optional[int] = Field(default=UNSET, alias="MaxFileSize")
    """The maximum size in kilobytes of migrated graph data stored in a .csv file before DMS bulk-loads the data to the
    Neptune target database. The default is 1,048,576 KB. If the bulk load is successful, DMS clears the bucket, ready
    to store the next batch of migrated graph data."""

    max_retry_count: Optional[int] = Field(default=UNSET, alias="MaxRetryCount")
    """The number of times for DMS to retry a bulk load of migrated graph data to the Neptune target database before
    raising an error. The default is 5."""

    iam_auth_enabled: Optional[bool] = Field(default=UNSET, alias="IamAuthEnabled")
    """If you want Identity and Access Management (IAM) authorization enabled for this endpoint, set this parameter to
    true. Then attach the appropriate IAM policy document to your service role specified by ServiceAccessRoleArn. The
    default is false."""


class NeptuneSettingsDict(TypedDict):
    service_access_role_arn: NotRequired[str]
    s3_bucket_name: str
    s3_bucket_folder: str
    error_retry_duration: NotRequired[int]
    max_file_size: NotRequired[int]
    max_retry_count: NotRequired[int]
    iam_auth_enabled: NotRequired[bool]
