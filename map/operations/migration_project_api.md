<!-- Generated file — do not edit; regenerated with the SDK. -->

# MigrationProjectApi — operations

Accessor: `client.migration_project_api` · Source: `amazon_dms/apis/migration_project_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.migration_project_api.create_migration_project

- **Route**: `POST /#CreateMigrationProject`
- **Auth**: `sigv4`
- **Signature**: `def create_migration_project(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateMigrationProjectErrorBody]`
- **Error**: `CreateMigrationProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceMigrationProjectApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_migration_project_api.py` |
| `CreateMigrationProjectErrorBody` | `amazon_dms/errors/create_migration_project_error.py` |

### client.migration_project_api.delete_migration_project

- **Route**: `POST /#DeleteMigrationProject`
- **Auth**: `sigv4`
- **Signature**: `def delete_migration_project(x_amz_target: XAmzTargetDeleteMigrationProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteMigrationProjectErrorBody]`
- **Error**: `DeleteMigrationProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteMigrationProjectOrStr` | `amazon_dms/models/enums/x_amz_target_delete_migration_project.py` |
| `DeleteMigrationProjectErrorBody` | `amazon_dms/errors/delete_migration_project_error.py` |

### client.migration_project_api.describe_migration_projects

- **Route**: `POST /#DescribeMigrationProjects`
- **Auth**: `sigv4`
- **Signature**: `def describe_migration_projects(x_amz_target: XAmzTargetDescribeMigrationProjectsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMigrationProjectsErrorBody]`
- **Error**: `DescribeMigrationProjectsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMigrationProjectsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_migration_projects.py` |
| `DescribeMigrationProjectsErrorBody` | `amazon_dms/errors/describe_migration_projects_error.py` |

### client.migration_project_api.modify_migration_project

- **Route**: `POST /#ModifyMigrationProject`
- **Auth**: `sigv4`
- **Signature**: `def modify_migration_project(x_amz_target: XAmzTargetModifyMigrationProjectOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyMigrationProjectErrorBody]`
- **Error**: `ModifyMigrationProjectErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyMigrationProjectOrStr` | `amazon_dms/models/enums/x_amz_target_modify_migration_project.py` |
| `ModifyMigrationProjectErrorBody` | `amazon_dms/errors/modify_migration_project_error.py` |

