<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataMigrationApi — operations

Accessor: `client.data_migration_api` · Source: `amazon_dms/apis/data_migration_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_migration_api.create_data_migration

- **Route**: `POST /#CreateDataMigration`
- **Auth**: `sigv4`
- **Signature**: `def create_data_migration(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDataMigrationErrorBody]`
- **Error**: `CreateDataMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceDataMigrationApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_data_migration_api.py` |
| `CreateDataMigrationErrorBody` | `amazon_dms/errors/create_data_migration_error.py` |

### client.data_migration_api.delete_data_migration

- **Route**: `POST /#DeleteDataMigration`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_migration(x_amz_target: XAmzTargetDeleteDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDataMigrationErrorBody]`
- **Error**: `DeleteDataMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDataMigrationOrStr` | `amazon_dms/models/enums/x_amz_target_delete_data_migration.py` |
| `DeleteDataMigrationErrorBody` | `amazon_dms/errors/delete_data_migration_error.py` |

### client.data_migration_api.describe_data_migrations

- **Route**: `POST /#DescribeDataMigrations`
- **Auth**: `sigv4`
- **Signature**: `def describe_data_migrations(x_amz_target: XAmzTargetDescribeDataMigrationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDataMigrationsErrorBody]`
- **Error**: `DescribeDataMigrationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDataMigrationsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_data_migrations.py` |
| `DescribeDataMigrationsErrorBody` | `amazon_dms/errors/describe_data_migrations_error.py` |

### client.data_migration_api.modify_data_migration

- **Route**: `POST /#ModifyDataMigration`
- **Auth**: `sigv4`
- **Signature**: `def modify_data_migration(x_amz_target: XAmzTargetModifyDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDataMigrationErrorBody]`
- **Error**: `ModifyDataMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyDataMigrationOrStr` | `amazon_dms/models/enums/x_amz_target_modify_data_migration.py` |
| `ModifyDataMigrationErrorBody` | `amazon_dms/errors/modify_data_migration_error.py` |

### client.data_migration_api.start_data_migration

- **Route**: `POST /#StartDataMigration`
- **Auth**: `sigv4`
- **Signature**: `def start_data_migration(x_amz_target: XAmzTargetStartDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDataMigrationErrorBody]`
- **Error**: `StartDataMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartDataMigrationOrStr` | `amazon_dms/models/enums/x_amz_target_start_data_migration.py` |
| `StartDataMigrationErrorBody` | `amazon_dms/errors/start_data_migration_error.py` |

### client.data_migration_api.stop_data_migration

- **Route**: `POST /#StopDataMigration`
- **Auth**: `sigv4`
- **Signature**: `def stop_data_migration(x_amz_target: XAmzTargetStopDataMigrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopDataMigrationErrorBody]`
- **Error**: `StopDataMigrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopDataMigrationOrStr` | `amazon_dms/models/enums/x_amz_target_stop_data_migration.py` |
| `StopDataMigrationErrorBody` | `amazon_dms/errors/stop_data_migration_error.py` |

