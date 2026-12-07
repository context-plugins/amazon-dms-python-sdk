from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteReplicationTaskAssessmentRun(str, Enum):
    AMAZON_DM_SV20160101_DELETE_REPLICATION_TASK_ASSESSMENT_RUN = "AmazonDMSv20160101.DeleteReplicationTaskAssessmentRun"

    __str__ = str.__str__


XAmzTargetDeleteReplicationTaskAssessmentRunOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteReplicationTaskAssessmentRun | str,
    open_enum_validator(XAmzTargetDeleteReplicationTaskAssessmentRun),
]
