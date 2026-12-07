<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReplicationTasks — operations

Accessor: `client.replication_tasks` · Source: `amazon_dms/apis/replication_tasks.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replication_tasks.create_replication_task2

- **Route**: `POST /#CreateReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_task2(x_amz_target: XAmzTargetCreateReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateReplicationTask2ErrorBody]`
- **Error**: `CreateReplicationTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_create_replication_task.py` |
| `CreateReplicationTask2ErrorBody` | `amazon_dms/errors/create_replication_task2_error.py` |

### client.replication_tasks.delete_replication_task2

- **Route**: `POST /#DeleteReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_task2(x_amz_target: XAmzTargetDeleteReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationTask2ErrorBody]`
- **Error**: `DeleteReplicationTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_delete_replication_task.py` |
| `DeleteReplicationTask2ErrorBody` | `amazon_dms/errors/delete_replication_task2_error.py` |

### client.replication_tasks.describe_replication_tasks2

- **Route**: `POST /#DescribeReplicationTasks`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_tasks2(x_amz_target: XAmzTargetDescribeReplicationTasksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationTasks2ErrorBody]`
- **Error**: `DescribeReplicationTasks2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationTasksOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_tasks.py` |
| `DescribeReplicationTasks2ErrorBody` | `amazon_dms/errors/describe_replication_tasks2_error.py` |

### client.replication_tasks.modify_replication_task2

- **Route**: `POST /#ModifyReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_task2(x_amz_target: XAmzTargetModifyReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationTask2ErrorBody]`
- **Error**: `ModifyReplicationTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_modify_replication_task.py` |
| `ModifyReplicationTask2ErrorBody` | `amazon_dms/errors/modify_replication_task2_error.py` |

### client.replication_tasks.start_replication_task2

- **Route**: `POST /#StartReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def start_replication_task2(x_amz_target: XAmzTargetStartReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartReplicationTask2ErrorBody]`
- **Error**: `StartReplicationTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_start_replication_task.py` |
| `StartReplicationTask2ErrorBody` | `amazon_dms/errors/start_replication_task2_error.py` |

### client.replication_tasks.stop_replication_task2

- **Route**: `POST /#StopReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def stop_replication_task2(x_amz_target: XAmzTargetStopReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopReplicationTask2ErrorBody]`
- **Error**: `StopReplicationTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_stop_replication_task.py` |
| `StopReplicationTask2ErrorBody` | `amazon_dms/errors/stop_replication_task2_error.py` |

