from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerShortInfoResponse(SdkBaseModel):
    server_id: Optional[str] = Field(default=UNSET, alias="ServerId")
    """The ID of a server in a Fleet Advisor collector inventory."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of a server in a Fleet Advisor collector inventory."""

    server_name: Optional[str] = Field(default=UNSET, alias="ServerName")
    """The name address of a server in a Fleet Advisor collector inventory."""


class ServerShortInfoResponseDict(TypedDict):
    server_id: NotRequired[str]
    ip_address: NotRequired[str]
    server_name: NotRequired[str]
