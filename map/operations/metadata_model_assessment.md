<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetadataModelAssessment — operations

Accessor: `client.metadata_model_assessment` · Source: `amazon_dms/apis/metadata_model_assessment.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metadata_model_assessment.describe_metadata_model_assessments

- **Route**: `POST /#DescribeMetadataModelAssessments`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model_assessments(x_amz_target: XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelAssessmentsErrorBody]`
- **Error**: `DescribeMetadataModelAssessmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsDatabaseMigrationServiceMetadataModelAssessmentApiOrStr` | `amazon_dms/models/enums/x_amz_target_aws_database_migration_service_metadata_model_assessment_api.py` |
| `DescribeMetadataModelAssessmentsErrorBody` | `amazon_dms/errors/describe_metadata_model_assessments_error.py` |

### client.metadata_model_assessment.export_metadata_model_assessment

- **Route**: `POST /#ExportMetadataModelAssessment`
- **Auth**: `sigv4`
- **Signature**: `def export_metadata_model_assessment(x_amz_target: XAmzTargetExportMetadataModelAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExportMetadataModelAssessmentErrorBody]`
- **Error**: `ExportMetadataModelAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExportMetadataModelAssessmentOrStr` | `amazon_dms/models/enums/x_amz_target_export_metadata_model_assessment.py` |
| `ExportMetadataModelAssessmentErrorBody` | `amazon_dms/errors/export_metadata_model_assessment_error.py` |

### client.metadata_model_assessment.start_metadata_model_assessment

- **Route**: `POST /#StartMetadataModelAssessment`
- **Auth**: `sigv4`
- **Signature**: `def start_metadata_model_assessment(x_amz_target: XAmzTargetStartMetadataModelAssessmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMetadataModelAssessmentErrorBody]`
- **Error**: `StartMetadataModelAssessmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMetadataModelAssessmentOrStr` | `amazon_dms/models/enums/x_amz_target_start_metadata_model_assessment.py` |
| `StartMetadataModelAssessmentErrorBody` | `amazon_dms/errors/start_metadata_model_assessment_error.py` |

