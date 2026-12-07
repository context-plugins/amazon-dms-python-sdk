<!-- Generated file — do not edit; regenerated with the SDK. -->

# Endpoints — operations

Accessor: `client.endpoints` · Source: `amazon_dms/apis/endpoints.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.endpoints.create_endpoint2

- **Route**: `POST /#CreateEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def create_endpoint2(x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEndpoint2ErrorBody]`
- **Error**: `CreateEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateEndpointOrStr` | `amazon_dms/models/enums/x_amz_target_create_endpoint.py` |
| `CreateEndpoint2ErrorBody` | `amazon_dms/errors/create_endpoint2_error.py` |

### client.endpoints.delete_endpoint2

- **Route**: `POST /#DeleteEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def delete_endpoint2(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEndpoint2ErrorBody]`
- **Error**: `DeleteEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEndpointOrStr` | `amazon_dms/models/enums/x_amz_target_delete_endpoint.py` |
| `DeleteEndpoint2ErrorBody` | `amazon_dms/errors/delete_endpoint2_error.py` |

### client.endpoints.describe_endpoints2

- **Route**: `POST /#DescribeEndpoints`
- **Auth**: `sigv4`
- **Signature**: `def describe_endpoints2(x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEndpoints2ErrorBody]`
- **Error**: `DescribeEndpoints2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEndpointsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_endpoints.py` |
| `DescribeEndpoints2ErrorBody` | `amazon_dms/errors/describe_endpoints2_error.py` |

### client.endpoints.modify_endpoint2

- **Route**: `POST /#ModifyEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def modify_endpoint2(x_amz_target: XAmzTargetModifyEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyEndpoint2ErrorBody]`
- **Error**: `ModifyEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyEndpointOrStr` | `amazon_dms/models/enums/x_amz_target_modify_endpoint.py` |
| `ModifyEndpoint2ErrorBody` | `amazon_dms/errors/modify_endpoint2_error.py` |

