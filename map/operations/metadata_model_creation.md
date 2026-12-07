<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetadataModelCreation — operations

Accessor: `client.metadata_model_creation` · Source: `amazon_dms/apis/metadata_model_creation.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metadata_model_creation.cancel_metadata_model_creation

- **Route**: `POST /#CancelMetadataModelCreation`
- **Auth**: `sigv4`
- **Signature**: `def cancel_metadata_model_creation(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelMetadataModelCreationErrorBody]`
- **Error**: `CancelMetadataModelCreationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceMetadataModelCreationApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_metadata_model_creation_api.py` |
| `CancelMetadataModelCreationErrorBody` | `amazon_dms/errors/cancel_metadata_model_creation_error.py` |

### client.metadata_model_creation.describe_metadata_model_creations

- **Route**: `POST /#DescribeMetadataModelCreations`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model_creations(x_amz_target: XAmzTargetDescribeMetadataModelCreationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelCreationsErrorBody]`
- **Error**: `DescribeMetadataModelCreationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetadataModelCreationsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_metadata_model_creations.py` |
| `DescribeMetadataModelCreationsErrorBody` | `amazon_dms/errors/describe_metadata_model_creations_error.py` |

### client.metadata_model_creation.start_metadata_model_creation

- **Route**: `POST /#StartMetadataModelCreation`
- **Auth**: `sigv4`
- **Signature**: `def start_metadata_model_creation(x_amz_target: XAmzTargetStartMetadataModelCreationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMetadataModelCreationErrorBody]`
- **Error**: `StartMetadataModelCreationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMetadataModelCreationOrStr` | `amazon_dms/models/enums/x_amz_target_start_metadata_model_creation.py` |
| `StartMetadataModelCreationErrorBody` | `amazon_dms/errors/start_metadata_model_creation_error.py` |

