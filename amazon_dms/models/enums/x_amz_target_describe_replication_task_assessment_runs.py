from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationTaskAssessmentRuns(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_ASSESSMENT_RUNS = "AmazonDMSv20160101.DescribeReplicationTaskAssessmentRuns"

    __str__ = str.__str__


XAmzTargetDescribeReplicationTaskAssessmentRunsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationTaskAssessmentRuns | str,
    open_enum_validator(XAmzTargetDescribeReplicationTaskAssessmentRuns),
]
