<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataProviderApi — operations

Accessor: `client.data_provider_api` · Source: `amazon_dms/apis/data_provider_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_provider_api.create_data_provider

- **Route**: `POST /#CreateDataProvider`
- **Auth**: `sigv4`
- **Signature**: `def create_data_provider(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDataProviderErrorBody]`
- **Error**: `CreateDataProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceDataProviderApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_data_provider_api.py` |
| `CreateDataProviderErrorBody` | `amazon_dms/errors/create_data_provider_error.py` |

### client.data_provider_api.delete_data_provider

- **Route**: `POST /#DeleteDataProvider`
- **Auth**: `sigv4`
- **Signature**: `def delete_data_provider(x_amz_target: XAmzTargetDeleteDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDataProviderErrorBody]`
- **Error**: `DeleteDataProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDataProviderOrStr` | `amazon_dms/models/enums/x_amz_target_delete_data_provider.py` |
| `DeleteDataProviderErrorBody` | `amazon_dms/errors/delete_data_provider_error.py` |

### client.data_provider_api.describe_data_providers

- **Route**: `POST /#DescribeDataProviders`
- **Auth**: `sigv4`
- **Signature**: `def describe_data_providers(x_amz_target: XAmzTargetDescribeDataProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDataProvidersErrorBody]`
- **Error**: `DescribeDataProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDataProvidersOrStr` | `amazon_dms/models/enums/x_amz_target_describe_data_providers.py` |
| `DescribeDataProvidersErrorBody` | `amazon_dms/errors/describe_data_providers_error.py` |

### client.data_provider_api.modify_data_provider

- **Route**: `POST /#ModifyDataProvider`
- **Auth**: `sigv4`
- **Signature**: `def modify_data_provider(x_amz_target: XAmzTargetModifyDataProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDataProviderErrorBody]`
- **Error**: `ModifyDataProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyDataProviderOrStr` | `amazon_dms/models/enums/x_amz_target_modify_data_provider.py` |
| `ModifyDataProviderErrorBody` | `amazon_dms/errors/modify_data_provider_error.py` |

