<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetadataModelConversion — operations

Accessor: `client.metadata_model_conversion` · Source: `amazon_dms/apis/metadata_model_conversion.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metadata_model_conversion.cancel_metadata_model_conversion

- **Route**: `POST /#CancelMetadataModelConversion`
- **Auth**: `sigv4`
- **Signature**: `def cancel_metadata_model_conversion(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelMetadataModelConversionErrorBody]`
- **Error**: `CancelMetadataModelConversionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceMetadataModelConversionApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_metadata_model_conversion_api.py` |
| `CancelMetadataModelConversionErrorBody` | `amazon_dms/errors/cancel_metadata_model_conversion_error.py` |

### client.metadata_model_conversion.describe_metadata_model_conversions

- **Route**: `POST /#DescribeMetadataModelConversions`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model_conversions(x_amz_target: XAmzTargetDescribeMetadataModelConversionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelConversionsErrorBody]`
- **Error**: `DescribeMetadataModelConversionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetadataModelConversionsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_metadata_model_conversions.py` |
| `DescribeMetadataModelConversionsErrorBody` | `amazon_dms/errors/describe_metadata_model_conversions_error.py` |

### client.metadata_model_conversion.start_metadata_model_conversion

- **Route**: `POST /#StartMetadataModelConversion`
- **Auth**: `sigv4`
- **Signature**: `def start_metadata_model_conversion(x_amz_target: XAmzTargetStartMetadataModelConversionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMetadataModelConversionErrorBody]`
- **Error**: `StartMetadataModelConversionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMetadataModelConversionOrStr` | `amazon_dms/models/enums/x_amz_target_start_metadata_model_conversion.py` |
| `StartMetadataModelConversionErrorBody` | `amazon_dms/errors/start_metadata_model_conversion_error.py` |

