<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_dms/apis/operations.py` · 20 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.describe_conversion_configuration

- **Route**: `POST /#DescribeConversionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def describe_conversion_configuration(x_amz_target: XAmzTargetDescribeConversionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConversionConfigurationErrorBody]`
- **Error**: `DescribeConversionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConversionConfigurationOrStr` | `amazon_dms/models/enums/x_amz_target_describe_conversion_configuration.py` |
| `DescribeConversionConfigurationErrorBody` | `amazon_dms/errors/describe_conversion_configuration_error.py` |

### client.operations.describe_engine_versions

- **Route**: `POST /#DescribeEngineVersions`
- **Auth**: `sigv4`
- **Signature**: `def describe_engine_versions(x_amz_target: XAmzTargetDescribeEngineVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEngineVersionsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_engine_versions.py` |

### client.operations.describe_extension_pack_associations

- **Route**: `POST /#DescribeExtensionPackAssociations`
- **Auth**: `sigv4`
- **Signature**: `def describe_extension_pack_associations(x_amz_target: XAmzTargetDescribeExtensionPackAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeExtensionPackAssociationsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_extension_pack_associations.py` |

### client.operations.describe_metadata_model

- **Route**: `POST /#DescribeMetadataModel`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model(x_amz_target: XAmzTargetDescribeMetadataModelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelErrorBody]`
- **Error**: `DescribeMetadataModelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetadataModelOrStr` | `amazon_dms/models/enums/x_amz_target_describe_metadata_model.py` |
| `DescribeMetadataModelErrorBody` | `amazon_dms/errors/describe_metadata_model_error.py` |

### client.operations.describe_metadata_model_children

- **Route**: `POST /#DescribeMetadataModelChildren`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model_children(x_amz_target: XAmzTargetDescribeMetadataModelChildrenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelChildrenErrorBody]`
- **Error**: `DescribeMetadataModelChildrenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetadataModelChildrenOrStr` | `amazon_dms/models/enums/x_amz_target_describe_metadata_model_children.py` |
| `DescribeMetadataModelChildrenErrorBody` | `amazon_dms/errors/describe_metadata_model_children_error.py` |

### client.operations.describe_metadata_model_exports_as_script

- **Route**: `POST /#DescribeMetadataModelExportsAsScript`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model_exports_as_script(x_amz_target: XAmzTargetDescribeMetadataModelExportsAsScriptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelExportsAsScriptErrorBody]`
- **Error**: `DescribeMetadataModelExportsAsScriptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetadataModelExportsAsScriptOrStr` | `amazon_dms/models/enums/x_amz_target_describe_metadata_model_exports_as_script.py` |
| `DescribeMetadataModelExportsAsScriptErrorBody` | `amazon_dms/errors/describe_metadata_model_exports_as_script_error.py` |

### client.operations.describe_metadata_model_exports_to_target

- **Route**: `POST /#DescribeMetadataModelExportsToTarget`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model_exports_to_target(x_amz_target: XAmzTargetDescribeMetadataModelExportsToTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelExportsToTargetErrorBody]`
- **Error**: `DescribeMetadataModelExportsToTargetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetadataModelExportsToTargetOrStr` | `amazon_dms/models/enums/x_amz_target_describe_metadata_model_exports_to_target.py` |
| `DescribeMetadataModelExportsToTargetErrorBody` | `amazon_dms/errors/describe_metadata_model_exports_to_target_error.py` |

### client.operations.describe_metadata_model_imports

- **Route**: `POST /#DescribeMetadataModelImports`
- **Auth**: `sigv4`
- **Signature**: `def describe_metadata_model_imports(x_amz_target: XAmzTargetDescribeMetadataModelImportsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMetadataModelImportsErrorBody]`
- **Error**: `DescribeMetadataModelImportsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMetadataModelImportsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_metadata_model_imports.py` |
| `DescribeMetadataModelImportsErrorBody` | `amazon_dms/errors/describe_metadata_model_imports_error.py` |

### client.operations.describe_replication_table_statistics

- **Route**: `POST /#DescribeReplicationTableStatistics`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_table_statistics(x_amz_target: XAmzTargetDescribeReplicationTableStatisticsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationTableStatisticsErrorBody]`
- **Error**: `DescribeReplicationTableStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationTableStatisticsOrStr` | `amazon_dms/models/enums/x_amz_target_describe_replication_table_statistics.py` |
| `DescribeReplicationTableStatisticsErrorBody` | `amazon_dms/errors/describe_replication_table_statistics_error.py` |

### client.operations.get_target_selection_rules

- **Route**: `POST /#GetTargetSelectionRules`
- **Auth**: `sigv4`
- **Signature**: `def get_target_selection_rules(x_amz_target: XAmzTargetGetTargetSelectionRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTargetSelectionRulesErrorBody]`
- **Error**: `GetTargetSelectionRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTargetSelectionRulesOrStr` | `amazon_dms/models/enums/x_amz_target_get_target_selection_rules.py` |
| `GetTargetSelectionRulesErrorBody` | `amazon_dms/errors/get_target_selection_rules_error.py` |

### client.operations.modify_conversion_configuration

- **Route**: `POST /#ModifyConversionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def modify_conversion_configuration(x_amz_target: XAmzTargetModifyConversionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyConversionConfigurationErrorBody]`
- **Error**: `ModifyConversionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyConversionConfigurationOrStr` | `amazon_dms/models/enums/x_amz_target_modify_conversion_configuration.py` |
| `ModifyConversionConfigurationErrorBody` | `amazon_dms/errors/modify_conversion_configuration_error.py` |

### client.operations.move_replication_task2

- **Route**: `POST /#MoveReplicationTask`
- **Auth**: `sigv4`
- **Signature**: `def move_replication_task2(x_amz_target: XAmzTargetMoveReplicationTaskOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MoveReplicationTask2ErrorBody]`
- **Error**: `MoveReplicationTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMoveReplicationTaskOrStr` | `amazon_dms/models/enums/x_amz_target_move_replication_task.py` |
| `MoveReplicationTask2ErrorBody` | `amazon_dms/errors/move_replication_task2_error.py` |

### client.operations.reboot_replication_instance2

- **Route**: `POST /#RebootReplicationInstance`
- **Auth**: `sigv4`
- **Signature**: `def reboot_replication_instance2(x_amz_target: XAmzTargetRebootReplicationInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootReplicationInstance2ErrorBody]`
- **Error**: `RebootReplicationInstance2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRebootReplicationInstanceOrStr` | `amazon_dms/models/enums/x_amz_target_reboot_replication_instance.py` |
| `RebootReplicationInstance2ErrorBody` | `amazon_dms/errors/reboot_replication_instance2_error.py` |

### client.operations.refresh_schemas2

- **Route**: `POST /#RefreshSchemas`
- **Auth**: `sigv4`
- **Signature**: `def refresh_schemas2(x_amz_target: XAmzTargetRefreshSchemasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RefreshSchemas2ErrorBody]`
- **Error**: `RefreshSchemas2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRefreshSchemasOrStr` | `amazon_dms/models/enums/x_amz_target_refresh_schemas.py` |
| `RefreshSchemas2ErrorBody` | `amazon_dms/errors/refresh_schemas2_error.py` |

### client.operations.reload_replication_tables

- **Route**: `POST /#ReloadReplicationTables`
- **Auth**: `sigv4`
- **Signature**: `def reload_replication_tables(x_amz_target: XAmzTargetReloadReplicationTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReloadReplicationTablesErrorBody]`
- **Error**: `ReloadReplicationTablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReloadReplicationTablesOrStr` | `amazon_dms/models/enums/x_amz_target_reload_replication_tables.py` |
| `ReloadReplicationTablesErrorBody` | `amazon_dms/errors/reload_replication_tables_error.py` |

### client.operations.reload_tables2

- **Route**: `POST /#ReloadTables`
- **Auth**: `sigv4`
- **Signature**: `def reload_tables2(x_amz_target: XAmzTargetReloadTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReloadTables2ErrorBody]`
- **Error**: `ReloadTables2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetReloadTablesOrStr` | `amazon_dms/models/enums/x_amz_target_reload_tables.py` |
| `ReloadTables2ErrorBody` | `amazon_dms/errors/reload_tables2_error.py` |

### client.operations.start_extension_pack_association

- **Route**: `POST /#StartExtensionPackAssociation`
- **Auth**: `sigv4`
- **Signature**: `def start_extension_pack_association(x_amz_target: XAmzTargetStartExtensionPackAssociationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartExtensionPackAssociationErrorBody]`
- **Error**: `StartExtensionPackAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartExtensionPackAssociationOrStr` | `amazon_dms/models/enums/x_amz_target_start_extension_pack_association.py` |
| `StartExtensionPackAssociationErrorBody` | `amazon_dms/errors/start_extension_pack_association_error.py` |

### client.operations.start_metadata_model_export_as_script

- **Route**: `POST /#StartMetadataModelExportAsScript`
- **Auth**: `sigv4`
- **Signature**: `def start_metadata_model_export_as_script(x_amz_target: XAmzTargetStartMetadataModelExportAsScriptOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMetadataModelExportAsScriptErrorBody]`
- **Error**: `StartMetadataModelExportAsScriptErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMetadataModelExportAsScriptOrStr` | `amazon_dms/models/enums/x_amz_target_start_metadata_model_export_as_script.py` |
| `StartMetadataModelExportAsScriptErrorBody` | `amazon_dms/errors/start_metadata_model_export_as_script_error.py` |

### client.operations.start_metadata_model_export_to_target

- **Route**: `POST /#StartMetadataModelExportToTarget`
- **Auth**: `sigv4`
- **Signature**: `def start_metadata_model_export_to_target(x_amz_target: XAmzTargetStartMetadataModelExportToTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMetadataModelExportToTargetErrorBody]`
- **Error**: `StartMetadataModelExportToTargetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMetadataModelExportToTargetOrStr` | `amazon_dms/models/enums/x_amz_target_start_metadata_model_export_to_target.py` |
| `StartMetadataModelExportToTargetErrorBody` | `amazon_dms/errors/start_metadata_model_export_to_target_error.py` |

### client.operations.start_metadata_model_import

- **Route**: `POST /#StartMetadataModelImport`
- **Auth**: `sigv4`
- **Signature**: `def start_metadata_model_import(x_amz_target: XAmzTargetStartMetadataModelImportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartMetadataModelImportErrorBody]`
- **Error**: `StartMetadataModelImportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartMetadataModelImportOrStr` | `amazon_dms/models/enums/x_amz_target_start_metadata_model_import.py` |
| `StartMetadataModelImportErrorBody` | `amazon_dms/errors/start_metadata_model_import_error.py` |

