<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReplicationApi — operations

Accessor: `client.replication_api` · Source: `amazon_dms/apis/replication_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replication_api.describe_replications

- **Route**: `POST /#DescribeReplications`
- **Auth**: `sigv4`
- **Signature**: `def describe_replications(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationsErrorBody]`
- **Error**: `DescribeReplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceReplicationApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_replication_api.py` |
| `DescribeReplicationsErrorBody` | `amazon_dms/errors/describe_replications_error.py` |

### client.replication_api.start_replication

- **Route**: `POST /#StartReplication`
- **Auth**: `sigv4`
- **Signature**: `def start_replication(x_amz_target: XAmzTargetStartReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartReplicationErrorBody]`
- **Error**: `StartReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartReplicationOrStr` | `amazon_dms/models/enums/x_amz_target_start_replication.py` |
| `StartReplicationErrorBody` | `amazon_dms/errors/start_replication_error.py` |

### client.replication_api.stop_replication

- **Route**: `POST /#StopReplication`
- **Auth**: `sigv4`
- **Signature**: `def stop_replication(x_amz_target: XAmzTargetStopReplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopReplicationErrorBody]`
- **Error**: `StopReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopReplicationOrStr` | `amazon_dms/models/enums/x_amz_target_stop_replication.py` |
| `StopReplicationErrorBody` | `amazon_dms/errors/stop_replication_error.py` |

