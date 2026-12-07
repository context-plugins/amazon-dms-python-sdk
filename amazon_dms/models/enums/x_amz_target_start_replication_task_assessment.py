from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartReplicationTaskAssessment(str, Enum):
    AMAZON_DM_SV20160101_START_REPLICATION_TASK_ASSESSMENT = "AmazonDMSv20160101.StartReplicationTaskAssessment"

    __str__ = str.__str__


XAmzTargetStartReplicationTaskAssessmentOrStr: TypeAlias = Annotated[
    XAmzTargetStartReplicationTaskAssessment | str, open_enum_validator(XAmzTargetStartReplicationTaskAssessment)
]
