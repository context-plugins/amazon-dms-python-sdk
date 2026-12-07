from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_profile import InstanceProfile, InstanceProfileDict


class CreateInstanceProfileResponse(SdkBaseModel):
    instance_profile: Optional[InstanceProfile] = Field(default=UNSET, alias="InstanceProfile")


class CreateInstanceProfileResponseDict(TypedDict):
    instance_profile: NotRequired[InstanceProfileDict]
