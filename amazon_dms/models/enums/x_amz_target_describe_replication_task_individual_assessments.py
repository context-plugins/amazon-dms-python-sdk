from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplicationTaskIndividualAssessments(str, Enum):
    AMAZON_DM_SV20160101_DESCRIBE_REPLICATION_TASK_INDIVIDUAL_ASSESSMENTS = "AmazonDMSv20160101.DescribeReplicationTaskIndividualAssessments"

    __str__ = str.__str__


XAmzTargetDescribeReplicationTaskIndividualAssessmentsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplicationTaskIndividualAssessments | str,
    open_enum_validator(XAmzTargetDescribeReplicationTaskIndividualAssessments),
]
