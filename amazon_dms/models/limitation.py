from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Limitation(SdkBaseModel):
    database_id: Optional[str] = Field(default=UNSET, alias="DatabaseId")
    """The identifier of the source database."""

    engine_name: Optional[str] = Field(default=UNSET, alias="EngineName")
    """The name of the target engine that Fleet Advisor should use in the target engine recommendation. Valid values
    include "rds-aurora-mysql", "rds-aurora-postgresql", "rds-mysql", "rds-oracle", "rds-sql-server", and
    "rds-postgresql"."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the limitation. Describes unsupported database features, migration action items, and other
    limitations."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the limitation. Provides additional information about the limitation, and includes recommended
    actions that you can take to address or avoid this limitation."""

    impact: Optional[str] = Field(default=UNSET, alias="Impact")
    """The impact of the limitation. You can use this parameter to prioritize limitations that you want to address.
    Valid values include "Blocker", "High", "Medium", and "Low"."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the limitation, such as action required, upgrade required, and limited feature."""


class LimitationDict(TypedDict):
    database_id: NotRequired[str]
    engine_name: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    impact: NotRequired[str]
    type_: NotRequired[str]
