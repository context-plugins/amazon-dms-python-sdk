from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SafeguardPolicy(str, Enum):
    """Use this attribute to minimize the need to access the backup log and enable DMS to prevent truncation using one
    of the following two methods. Start transactions in the database: This is the default method. When this method is
    used, DMS prevents TLOG truncation by mimicking a transaction in the database. As long as such a transaction is
    open, changes that appear after the transaction started aren't truncated. If you need Microsoft Replication to be
    enabled in your database, then you must choose this method. Exclusively use sp_repldone within a single task: When
    this method is used, DMS reads th"""

    RELY_ON_SQL_SERVER_REPLICATION_AGENT = "rely-on-sql-server-replication-agent"
    EXCLUSIVE_AUTOMATIC_TRUNCATION = "exclusive-automatic-truncation"
    SHARED_AUTOMATIC_TRUNCATION = "shared-automatic-truncation"

    __str__ = str.__str__


SafeguardPolicyOrStr: TypeAlias = Annotated[SafeguardPolicy | str, open_enum_validator(SafeguardPolicy)]
