<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReplicationInstances — operations

Accessor: `client.replication_instances` · Source: `amazon_dms/apis/replication_instances.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replication_instances.create_replication_instance2

- **Route**: `POST /#CreateReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_instance2(x_amz_target: XAmzTargetCreateReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateReplicationInstance2ErrorBody]`
- **Error**: `CreateReplicationInstance2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_create_replication_instance.py` |
| `CreateReplicationInstance2ErrorBody` | `amazon_dms/errors/create_replication_instance2_error.py` |

### client.replication_instances.delete_replication_instance2

- **Route**: `POST /#DeleteReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_instance2(x_amz_target: XAmzTargetDeleteReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationInstance2ErrorBody]`
- **Error**: `DeleteReplicationInstance2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_delete_replication_instance.py` |
| `DeleteReplicationInstance2ErrorBody` | `amazon_dms/errors/delete_replication_instance2_error.py` |

### client.replication_instances.describe_replication_instances2

- **Route**: `POST /#DescribeReplicationInstances`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_instances2(x_amz_target: XAmzTargetDescribeReplicationInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationInstances2ErrorBody]`
- **Error**: `DescribeReplicationInstances2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationInstancesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_instances.py` |
| `DescribeReplicationInstances2ErrorBody` | `amazon_dms/errors/describe_replication_instances2_error.py` |

### client.replication_instances.modify_replication_instance2

- **Route**: `POST /#ModifyReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_instance2(x_amz_target: XAmzTargetModifyReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationInstance2ErrorBody]`
- **Error**: `ModifyReplicationInstance2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_modify_replication_instance.py` |
| `ModifyReplicationInstance2ErrorBody` | `amazon_dms/errors/modify_replication_instance2_error.py` |

