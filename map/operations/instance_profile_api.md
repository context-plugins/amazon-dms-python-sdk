<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceProfileApi — operations

Accessor: `client.instance_profile_api` · Source: `amazon_dms/apis/instance_profile_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_profile_api.create_instance_profile

- **Route**: `POST /#CreateInstanceProfile`
- **Auth**: `sigv4`
- **Signature**: `def create_instance_profile(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstanceProfileErrorBody]`
- **Error**: `CreateInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceInstanceProfileApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_instance_profile_api.py` |
| `CreateInstanceProfileErrorBody` | `amazon_dms/errors/create_instance_profile_error.py` |

### client.instance_profile_api.delete_instance_profile

- **Route**: `POST /#DeleteInstanceProfile`
- **Auth**: `sigv4`
- **Signature**: `def delete_instance_profile(x_amz_target: XAmzTargetDeleteInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInstanceProfileErrorBody]`
- **Error**: `DeleteInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInstanceProfileOrStr` | `amazon_dms/models/enums/x_amz_target_delete_instance_profile.py` |
| `DeleteInstanceProfileErrorBody` | `amazon_dms/errors/delete_instance_profile_error.py` |

### client.instance_profile_api.describe_instance_profiles

- **Route**: `POST /#DescribeInstanceProfiles`
- **Auth**: `sigv4`
- **Signature**: `def describe_instance_profiles(x_amz_target: XAmzTargetDescribeInstanceProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInstanceProfilesErrorBody]`
- **Error**: `DescribeInstanceProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeInstanceProfilesOrStr` | `amazon_dms/models/enums/x_amz_target_describe_instance_profiles.py` |
| `DescribeInstanceProfilesErrorBody` | `amazon_dms/errors/describe_instance_profiles_error.py` |

### client.instance_profile_api.modify_instance_profile

- **Route**: `POST /#ModifyInstanceProfile`
- **Auth**: `sigv4`
- **Signature**: `def modify_instance_profile(x_amz_target: XAmzTargetModifyInstanceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyInstanceProfileErrorBody]`
- **Error**: `ModifyInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyInstanceProfileOrStr` | `amazon_dms/models/enums/x_amz_target_modify_instance_profile.py` |
| `ModifyInstanceProfileErrorBody` | `amazon_dms/errors/modify_instance_profile_error.py` |

