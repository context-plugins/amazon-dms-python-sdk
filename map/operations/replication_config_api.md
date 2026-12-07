<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReplicationConfigApi — operations

Accessor: `client.replication_config_api` · Source: `amazon_dms/apis/replication_config_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.replication_config_api.create_replication_config

- **Route**: `POST /#CreateReplicationConfig`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_config(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateReplicationConfigErrorBody]`
- **Error**: `CreateReplicationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceReplicationConfigApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_replication_config_api.py` |
| `CreateReplicationConfigErrorBody` | `amazon_dms/errors/create_replication_config_error.py` |

### client.replication_config_api.delete_replication_config

- **Route**: `POST /#DeleteReplicationConfig`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_config(x_amz_target: XAmzTargetDeleteReplicationConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReplicationConfigErrorBody]`
- **Error**: `DeleteReplicationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteReplicationConfigOrStr` | `amazon_dms/models/enums/x_amz_target_delete_replication_config.py` |
| `DeleteReplicationConfigErrorBody` | `amazon_dms/errors/delete_replication_config_error.py` |

### client.replication_config_api.describe_replication_configs

- **Route**: `POST /#DescribeReplicationConfigs`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_configs(x_amz_target: XAmzTargetDescribeReplicationConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationConfigsErrorBody]`
- **Error**: `DescribeReplicationConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationConfigsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_configs.py` |
| `DescribeReplicationConfigsErrorBody` | `amazon_dms/errors/describe_replication_configs_error.py` |

### client.replication_config_api.modify_replication_config

- **Route**: `POST /#ModifyReplicationConfig`
- **Auth**: `sigv4`
- **Signature**: `def modify_replication_config(x_amz_target: XAmzTargetModifyReplicationConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReplicationConfigErrorBody]`
- **Error**: `ModifyReplicationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyReplicationConfigOrStr` | `amazon_dms/models/enums/x_amz_target_modify_replication_config.py` |
| `ModifyReplicationConfigErrorBody` | `amazon_dms/errors/modify_replication_config_error.py` |

