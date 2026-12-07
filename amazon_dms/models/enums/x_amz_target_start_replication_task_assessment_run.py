from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartReplicationTaskAssessmentRun(str, Enum):
    AMAZON_DM_SV20160101_START_REPLICATION_TASK_ASSESSMENT_RUN = "AmazonDMSv20160101.StartReplicationTaskAssessmentRun"

    __str__ = str.__str__


XAmzTargetStartReplicationTaskAssessmentRunOrStr: TypeAlias = Annotated[
    XAmzTargetStartReplicationTaskAssessmentRun | str, open_enum_validator(XAmzTargetStartReplicationTaskAssessmentRun)
]
