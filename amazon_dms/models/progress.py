from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .processed_object import ProcessedObject, ProcessedObjectDict


class Progress(SdkBaseModel):
    progress_percent: Optional[float] = Field(default=UNSET, alias="ProgressPercent")
    """The percent complete for the current step of the schema conversion operation."""

    total_objects: Optional[int] = Field(default=UNSET, alias="TotalObjects")
    """The number of objects in this schema conversion operation."""

    progress_step: Optional[str] = Field(default=UNSET, alias="ProgressStep")
    """The step of the schema conversion operation. This parameter can store one of the following values: IN_PROGRESS –
    The operation is running. LOADING_METADATA – Loads metadata from the source database. COUNTING_OBJECTS – Determines
    the number of objects involved in the operation. ANALYZING – Analyzes the source database objects. CONVERTING –
    Converts the source database objects to a format compatible with the target database. APPLYING – Applies the
    converted code to the target database. FINISHED – The operation completed successfully."""

    processed_object: Optional[ProcessedObject] = Field(default=UNSET, alias="ProcessedObject")


class ProgressDict(TypedDict):
    progress_percent: NotRequired[float]
    total_objects: NotRequired[int]
    progress_step: NotRequired[str]
    processed_object: NotRequired[ProcessedObjectDict]
