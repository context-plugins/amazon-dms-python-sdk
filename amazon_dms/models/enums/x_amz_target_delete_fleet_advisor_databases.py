from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFleetAdvisorDatabases(str, Enum):
    AMAZON_DM_SV20160101_DELETE_FLEET_ADVISOR_DATABASES = "AmazonDMSv20160101.DeleteFleetAdvisorDatabases"

    __str__ = str.__str__


XAmzTargetDeleteFleetAdvisorDatabasesOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFleetAdvisorDatabases | str, open_enum_validator(XAmzTargetDeleteFleetAdvisorDatabases)
]
