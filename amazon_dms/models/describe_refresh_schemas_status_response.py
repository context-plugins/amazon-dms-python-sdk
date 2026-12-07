from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .refresh_schemas_status import RefreshSchemasStatus, RefreshSchemasStatusDict


class DescribeRefreshSchemasStatusResponse(SdkBaseModel):
    refresh_schemas_status: Optional[RefreshSchemasStatus] = Field(default=UNSET, alias="RefreshSchemasStatus")


class DescribeRefreshSchemasStatusResponseDict(TypedDict):
    refresh_schemas_status: NotRequired[RefreshSchemasStatusDict]
