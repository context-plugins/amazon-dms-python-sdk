from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.table_preparation_mode import TablePreparationModeOrStr


class TargetDataSetting(SdkBaseModel):
    table_preparation_mode: Optional[TablePreparationModeOrStr] = Field(default=UNSET, alias="TablePreparationMode")
    """This setting determines how DMS handles the target tables before starting a data migration, either by leaving
    them untouched, dropping and recreating them, or truncating the existing data in the target tables."""


class TargetDataSettingDict(TypedDict):
    table_preparation_mode: NotRequired[TablePreparationModeOrStr]
