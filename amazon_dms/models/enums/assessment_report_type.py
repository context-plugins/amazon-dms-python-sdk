from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssessmentReportType(str, Enum):
    PDF = "pdf"
    CSV = "csv"

    __str__ = str.__str__


AssessmentReportTypeOrStr: TypeAlias = Annotated[AssessmentReportType | str, open_enum_validator(AssessmentReportType)]
