from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class CreateEndpointResponse(SdkBaseModel):
    endpoint: Optional[Endpoint] = Field(default=UNSET, alias="Endpoint")


class CreateEndpointResponseDict(TypedDict):
    endpoint: NotRequired[EndpointDict]
