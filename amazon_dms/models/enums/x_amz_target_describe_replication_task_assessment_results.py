from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationTaskAssessmentResults(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_ASSESSMENT_RESULTS = "AmazonDMSv20160101.DescribeReplicationTaskAssessmentResults"

    __str__ = str.__str__


XAmzTargetDescribeReplicationTaskAssessmentResultsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationTaskAssessmentResults | str,
    open_enum_validator(XAmzTargetDescribeReplicationTaskAssessmentResults),
]
