from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeMigrationProjects(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_MIGRATION_PROJECTS = "AmazonDMSv20160101.DescribeMigrationProjects"

    __str__ = str.__str__


XAmzTargetDescribeMigrationProjectsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeMigrationProjects | str, open_enum_validator(XAmzTargetDescribeMigrationProjects)
]
