from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeRefreshSchemasStatusMessage(SdkBaseModel):
    endpoint_arn: str = Field(alias="EndpointArn")
    """The Amazon Resource Name (ARN) string that uniquely identifies the endpoint."""


class DescribeRefreshSchemasStatusMessageDict(TypedDict):
    endpoint_arn: str
