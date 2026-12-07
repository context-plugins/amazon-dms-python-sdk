from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCancelReplicationTaskAssessmentRun(str, Enum):
    AMAZON_DM_SV20160101_CANCEL_REPLICATION_TASK_ASSESSMENT_RUN = "AmazonDMSv20160101.CancelReplicationTaskAssessmentRun"

    __str__ = str.__str__


XAmzTargetCancelReplicationTaskAssessmentRunOrStr: TypeAlias = Annotated[
    XAmzTargetCancelReplicationTaskAssessmentRun | str,
    open_enum_validator(XAmzTargetCancelReplicationTaskAssessmentRun),
]
