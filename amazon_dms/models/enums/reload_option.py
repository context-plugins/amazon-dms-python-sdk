from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReloadOption(str, Enum):
    """Options for reload. Specify data-reload to reload the data and re-validate it if validation is enabled. Specify
    validate-only to re-validate the table. This option applies only when validation is enabled for the task. Valid
    values: data-reload, validate-only Default value is data-reload."""

    DATA_RELOAD = "data-reload"
    VALIDATE_ONLY = "validate-only"

    __str__ = str.__str__


ReloadOptionOrStr: TypeAlias = Annotated[ReloadOption | str, open_enum_validator(ReloadOption)]
