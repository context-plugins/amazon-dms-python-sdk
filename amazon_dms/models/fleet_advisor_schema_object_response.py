from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FleetAdvisorSchemaObjectResponse(SdkBaseModel):
    schema_id: Optional[str] = Field(default=UNSET, alias="SchemaId")
    """The ID of a schema object in a Fleet Advisor collector inventory."""

    object_type: Optional[str] = Field(default=UNSET, alias="ObjectType")
    """The type of the schema object, as reported by the database engine. Examples include the following: function
    trigger SYSTEM_TABLE QUEUE"""

    number_of_objects: Optional[int] = Field(default=UNSET, alias="NumberOfObjects")
    """The number of objects in a schema object in a Fleet Advisor collector inventory."""

    code_line_count: Optional[int] = Field(default=UNSET, alias="CodeLineCount")
    """The number of lines of code in a schema object in a Fleet Advisor collector inventory."""

    code_size: Optional[int] = Field(default=UNSET, alias="CodeSize")
    """The size level of the code in a schema object in a Fleet Advisor collector inventory."""


class FleetAdvisorSchemaObjectResponseDict(TypedDict):
    schema_id: NotRequired[str]
    object_type: NotRequired[str]
    number_of_objects: NotRequired[int]
    code_line_count: NotRequired[int]
    code_size: NotRequired[int]
