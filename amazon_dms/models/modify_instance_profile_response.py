from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_profile import InstanceProfile, InstanceProfileDict


class ModifyInstanceProfileResponse(SdkBaseModel):
    instance_profile: Optional[InstanceProfile] = Field(default=UNSET, alias="InstanceProfile")


class ModifyInstanceProfileResponseDict(TypedDict):
    instance_profile: NotRequired[InstanceProfileDict]
