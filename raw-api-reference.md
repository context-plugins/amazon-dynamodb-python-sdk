# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDynamodbClient](amazon_dynamodb/client.py)

## Backups

> Source: [Backups](amazon_dynamodb/apis/backups.py)

<details>
<summary><code>def create_backup(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBackupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a backup for an existing table. Each time you create an on-demand backup, the entire table data is backed up. There is no limit to the number of on-demand backups that can be taken. When you create an on-demand backup, a time marker of the request is cataloged, and the backup is created asynchronously, by applying all changes until the time of the request to the last full table snapshot. Backup requests are processed instantaneously and become available for restore within minutes. You can call CreateBackup at a maximum rate of 50 times per second. All backups in DynamoDB work without consuming any provisioned throughput on the table. If you submit a backup request on 2018-12-14 at 14:25:00, the backup is guaranteed to contain all data committed to the table up to 14:24:00, and data committed after 14:26:00 will not be. The backup might contain data modifications made between 14:24:00 and 14:26:00. On-demand backup does not support causal consistency. Along with data, the following are also included on the backups: Global secondary indexes (GSIs) Local secondary indexes (LSIs) Streams Provisioned read and write capacity

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.create_backup(XAmzTarget.DYNAMO_DB_20120810_CREATE_BACKUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBackupErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.create_backup(XAmzTarget.DYNAMO_DB_20120810_CREATE_BACKUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBackupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_dynamodb/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [CreateBackupErrorBody](amazon_dynamodb/errors/create_backup_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBackupErrorBody](amazon_dynamodb/errors/create_backup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_backup(x_amz_target: XAmzTargetDeleteBackupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBackupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing backup of a table. You can call DeleteBackup at a maximum rate of 10 times per second.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.delete_backup(XAmzTargetDeleteBackup.DYNAMO_DB_20120810_DELETE_BACKUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBackupErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.delete_backup(
    XAmzTargetDeleteBackup.DYNAMO_DB_20120810_DELETE_BACKUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBackupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBackupOrStr](amazon_dynamodb/models/enums/x_amz_target_delete_backup.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DeleteBackupErrorBody](amazon_dynamodb/errors/delete_backup_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBackupErrorBody](amazon_dynamodb/errors/delete_backup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_backup(x_amz_target: XAmzTargetDescribeBackupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBackupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes an existing backup of a table. You can call DescribeBackup at a maximum rate of 10 times per second.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.describe_backup(XAmzTargetDescribeBackup.DYNAMO_DB_20120810_DESCRIBE_BACKUP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBackupErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.describe_backup(
    XAmzTargetDescribeBackup.DYNAMO_DB_20120810_DESCRIBE_BACKUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBackupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBackupOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_backup.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeBackupErrorBody](amazon_dynamodb/errors/describe_backup_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBackupErrorBody](amazon_dynamodb/errors/describe_backup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_continuous_backups(x_amz_target: XAmzTargetDescribeContinuousBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeContinuousBackupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks the status of continuous backups and point in time recovery on the specified table. Continuous backups are ENABLED on all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus will be set to ENABLED. After continuous backups and point in time recovery are enabled, you can restore to any point in time within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is typically 5 minutes before the current time. You can restore your table to any point in time in the last 35 days. You can set the recovery period to any value between 1 and 35 days. You can call DescribeContinuousBackups at a maximum rate of 10 times per second.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.describe_continuous_backups(
    XAmzTargetDescribeContinuousBackups.DYNAMO_DB_20120810_DESCRIBE_CONTINUOUS_BACKUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContinuousBackupsErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.describe_continuous_backups(
    XAmzTargetDescribeContinuousBackups.DYNAMO_DB_20120810_DESCRIBE_CONTINUOUS_BACKUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContinuousBackupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeContinuousBackupsOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_continuous_backups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeContinuousBackupsErrorBody](amazon_dynamodb/errors/describe_continuous_backups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeContinuousBackupsErrorBody](amazon_dynamodb/errors/describe_continuous_backups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_backups(x_amz_target: XAmzTargetListBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBackupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List DynamoDB backups that are associated with an Amazon Web Services account and weren't made with Amazon Web Services Backup. To list these backups for a given table, specify TableName. ListBackups returns a paginated list of results with at most 1 MB worth of items in a page. You can also specify a maximum number of entries to be returned in a page. In the request, start time is inclusive, but end time is exclusive. Note that these boundaries are for the time at which the original backup was requested. You can call ListBackups a maximum of five times per second. If you want to retrieve the complete list of backups made with Amazon Web Services Backup, use the Amazon Web Services Backup list API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.list_backups(XAmzTargetListBackups.DYNAMO_DB_20120810_LIST_BACKUPS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBackupsErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.list_backups(
    XAmzTargetListBackups.DYNAMO_DB_20120810_LIST_BACKUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBackupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBackupsOrStr](amazon_dynamodb/models/enums/x_amz_target_list_backups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListBackupsErrorBody](amazon_dynamodb/errors/list_backups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBackupsErrorBody](amazon_dynamodb/errors/list_backups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_table_from_backup(x_amz_target: XAmzTargetRestoreTableFromBackupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreTableFromBackupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new table from an existing backup. Any number of users can execute up to 50 concurrent restores (any type of restore) in a given account. You can call RestoreTableFromBackup at a maximum rate of 10 times per second. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.restore_table_from_backup(
    XAmzTargetRestoreTableFromBackup.DYNAMO_DB_20120810_RESTORE_TABLE_FROM_BACKUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableFromBackupErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.restore_table_from_backup(
    XAmzTargetRestoreTableFromBackup.DYNAMO_DB_20120810_RESTORE_TABLE_FROM_BACKUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableFromBackupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreTableFromBackupOrStr](amazon_dynamodb/models/enums/x_amz_target_restore_table_from_backup.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [RestoreTableFromBackupErrorBody](amazon_dynamodb/errors/restore_table_from_backup_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreTableFromBackupErrorBody](amazon_dynamodb/errors/restore_table_from_backup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_table_to_point_in_time(x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreTableToPointInTimeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores the specified table to the specified point in time within EarliestRestorableDateTime and LatestRestorableDateTime. You can restore your table to any point in time in the last 35 days. You can set the recovery period to any value between 1 and 35 days. Any number of users can execute up to 50 concurrent restores (any type of restore) in a given account. When you restore using point in time recovery, DynamoDB restores your table data to the state based on the selected date and time (day:hour:minute:second) to a new table. Along with data, the following are also included on the new restored table using point in time recovery: Global secondary indexes (GSIs) Local secondary indexes (LSIs) Provisioned read and write capacity Encryption settings All these settings come from the current settings of the source table at the time of restore. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings Point in time recovery settings

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.restore_table_to_point_in_time(
    XAmzTargetRestoreTableToPointInTime.DYNAMO_DB_20120810_RESTORE_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableToPointInTimeErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.restore_table_to_point_in_time(
    XAmzTargetRestoreTableToPointInTime.DYNAMO_DB_20120810_RESTORE_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableToPointInTimeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreTableToPointInTimeOrStr](amazon_dynamodb/models/enums/x_amz_target_restore_table_to_point_in_time.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [RestoreTableToPointInTimeErrorBody](amazon_dynamodb/errors/restore_table_to_point_in_time_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreTableToPointInTimeErrorBody](amazon_dynamodb/errors/restore_table_to_point_in_time_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_continuous_backups(x_amz_target: XAmzTargetUpdateContinuousBackupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContinuousBackupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

UpdateContinuousBackups enables or disables point in time recovery for the specified table. A successful UpdateContinuousBackups call returns the current ContinuousBackupsDescription. Continuous backups are ENABLED on all tables at table creation. If point in time recovery is enabled, PointInTimeRecoveryStatus will be set to ENABLED. Once continuous backups and point in time recovery are enabled, you can restore to any point in time within EarliestRestorableDateTime and LatestRestorableDateTime. LatestRestorableDateTime is typically 5 minutes before the current time. You can restore your table to any point in time in the last 35 days. You can set the RecoveryPeriodInDays to any value between 1 and 35 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.backups.with_raw_response.update_continuous_backups(
    XAmzTargetUpdateContinuousBackups.DYNAMO_DB_20120810_UPDATE_CONTINUOUS_BACKUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContinuousBackupsErrorBody
```

**Async**

```python
result = await async_client.backups.with_raw_response.update_continuous_backups(
    XAmzTargetUpdateContinuousBackups.DYNAMO_DB_20120810_UPDATE_CONTINUOUS_BACKUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContinuousBackupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContinuousBackupsOrStr](amazon_dynamodb/models/enums/x_amz_target_update_continuous_backups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateContinuousBackupsErrorBody](amazon_dynamodb/errors/update_continuous_backups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContinuousBackupsErrorBody](amazon_dynamodb/errors/update_continuous_backups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Batch

> Source: [Batch](amazon_dynamodb/apis/batch.py)

<details>
<summary><code>def batch_execute_statement(x_amz_target: XAmzTargetAmazonDynamoDbBatchApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchExecuteStatementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation allows you to perform batch reads or writes on data stored in DynamoDB, using PartiQL. Each read statement in a BatchExecuteStatement must specify an equality condition on all key attributes. This enforces that each SELECT statement in a batch returns at most a single item. For more information, see Running batch operations with PartiQL for DynamoDB . The entire batch must consist of either read statements or write statements, you cannot mix both in one batch. A HTTP 200 response does not mean that all statements in the BatchExecuteStatement succeeded. Error details for individual statements can be found under the Error field of the BatchStatementResponse for each statement.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch.with_raw_response.batch_execute_statement(
    XAmzTargetAmazonDynamoDbBatchApi.DYNAMO_DB_20120810_BATCH_EXECUTE_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchExecuteStatementErrorBody
```

**Async**

```python
result = await async_client.batch.with_raw_response.batch_execute_statement(
    XAmzTargetAmazonDynamoDbBatchApi.DYNAMO_DB_20120810_BATCH_EXECUTE_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchExecuteStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbBatchApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_batch_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [BatchExecuteStatementErrorBody](amazon_dynamodb/errors/batch_execute_statement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchExecuteStatementErrorBody](amazon_dynamodb/errors/batch_execute_statement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_item(x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The BatchGetItem operation returns the attributes of one or more items from one or more tables. You identify requested items by primary key. A single operation can retrieve up to 16 MB of data, which can contain as many as 100 items. BatchGetItem returns a partial result if the response size limit is exceeded, the table's provisioned throughput is exceeded, more than 1MB per partition is requested, or an internal processing failure occurs. If a partial result is returned, the operation returns a value for UnprocessedKeys. You can use this value to retry the operation starting with the next item to get. If you request more than 100 items, BatchGetItem returns a ValidationException with the message "Too many items requested for the BatchGetItem call." For example, if you ask to retrieve 100 items, but each individual item is 300 KB in size, the system returns 52 items (so as not to exceed the 16 MB limit). It also returns an appropriate UnprocessedKeys value so you can get the next page of results. If desired, your application can include its own logic to assemble the pages of results into one dataset. If none of the items can be processed due to insufficient provisioned throughput o

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch.with_raw_response.batch_get_item(XAmzTargetBatchGetItem.DYNAMO_DB_20120810_BATCH_GET_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetItemErrorBody
```

**Async**

```python
result = await async_client.batch.with_raw_response.batch_get_item(
    XAmzTargetBatchGetItem.DYNAMO_DB_20120810_BATCH_GET_ITEM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetItemOrStr](amazon_dynamodb/models/enums/x_amz_target_batch_get_item.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [BatchGetItemErrorBody](amazon_dynamodb/errors/batch_get_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetItemErrorBody](amazon_dynamodb/errors/batch_get_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_write_item(x_amz_target: XAmzTargetBatchWriteItemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchWriteItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The BatchWriteItem operation puts or deletes multiple items in one or more tables. A single call to BatchWriteItem can transmit up to 16MB of data over the network, consisting of up to 25 item put or delete operations. While individual items can be up to 400 KB once stored, it's important to note that an item's representation might be greater than 400KB while being sent in DynamoDB's JSON format for the API call. For more details on this distinction, see Naming Rules and Data Types. BatchWriteItem cannot update items. If you perform a BatchWriteItem operation on an existing item, that item's values will be overwritten by the operation and it will appear like it was updated. To update items, we recommend you use the UpdateItem action. The individual PutItem and DeleteItem operations specified in BatchWriteItem are atomic; however BatchWriteItem as a whole is not. If any requested operations fail because the table's provisioned throughput is exceeded or an internal processing failure occurs, the failed operations are returned in the UnprocessedItems response parameter. You can investigate and optionally resend the requests. Typically, you would call BatchWriteItem in a loop. Each ite

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch.with_raw_response.batch_write_item(XAmzTargetBatchWriteItem.DYNAMO_DB_20120810_BATCH_WRITE_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchWriteItemErrorBody
```

**Async**

```python
result = await async_client.batch.with_raw_response.batch_write_item(
    XAmzTargetBatchWriteItem.DYNAMO_DB_20120810_BATCH_WRITE_ITEM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchWriteItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchWriteItemOrStr](amazon_dynamodb/models/enums/x_amz_target_batch_write_item.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [BatchWriteItemErrorBody](amazon_dynamodb/errors/batch_write_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchWriteItemErrorBody](amazon_dynamodb/errors/batch_write_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BulkOperation

> Source: [BulkOperation](amazon_dynamodb/apis/bulk_operation.py)

<details>
<summary><code>def cancel_bulk_operation(x_amz_target: XAmzTargetAmazonDynamoDbBulkOperationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelBulkOperationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an in-progress bulk operation asynchronously. Cancellation doesn't remove items that the operation has already written. Use DescribeBulkOperation to monitor the operation until it reaches a terminal status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.cancel_bulk_operation(
    XAmzTargetAmazonDynamoDbBulkOperationApi.DYNAMO_DB_20120810_CANCEL_BULK_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBulkOperationErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.cancel_bulk_operation(
    XAmzTargetAmazonDynamoDbBulkOperationApi.DYNAMO_DB_20120810_CANCEL_BULK_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBulkOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbBulkOperationApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_bulk_operation_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [CancelBulkOperationErrorBody](amazon_dynamodb/errors/cancel_bulk_operation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelBulkOperationErrorBody](amazon_dynamodb/errors/cancel_bulk_operation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def decrease_replication_factor(x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DecreaseReplicationFactorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more nodes from a DAX cluster. You cannot use DecreaseReplicationFactor to remove the last node in a DAX cluster. If you need to do this, use DeleteCluster instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.decrease_replication_factor(
    XAmzTargetDecreaseReplicationFactor.AMAZON_DAXV3_DECREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseReplicationFactorErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.decrease_replication_factor(
    XAmzTargetDecreaseReplicationFactor.AMAZON_DAXV3_DECREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseReplicationFactorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDecreaseReplicationFactorOrStr](amazon_dynamodb/models/enums/x_amz_target_decrease_replication_factor.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DecreaseReplicationFactorErrorBody](amazon_dynamodb/errors/decrease_replication_factor_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DecreaseReplicationFactorErrorBody](amazon_dynamodb/errors/decrease_replication_factor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_bulk_operation(x_amz_target: XAmzTargetDescribeBulkOperationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBulkOperationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified bulk operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.describe_bulk_operation(
    XAmzTargetDescribeBulkOperation.DYNAMO_DB_20120810_DESCRIBE_BULK_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBulkOperationErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.describe_bulk_operation(
    XAmzTargetDescribeBulkOperation.DYNAMO_DB_20120810_DESCRIBE_BULK_OPERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBulkOperationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBulkOperationOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_bulk_operation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeBulkOperationErrorBody](amazon_dynamodb/errors/describe_bulk_operation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBulkOperationErrorBody](amazon_dynamodb/errors/describe_bulk_operation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def increase_replication_factor(x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IncreaseReplicationFactorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more nodes to a DAX cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.increase_replication_factor(
    XAmzTargetIncreaseReplicationFactor.AMAZON_DAXV3_INCREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseReplicationFactorErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.increase_replication_factor(
    XAmzTargetIncreaseReplicationFactor.AMAZON_DAXV3_INCREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseReplicationFactorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetIncreaseReplicationFactorOrStr](amazon_dynamodb/models/enums/x_amz_target_increase_replication_factor.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [IncreaseReplicationFactorErrorBody](amazon_dynamodb/errors/increase_replication_factor_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IncreaseReplicationFactorErrorBody](amazon_dynamodb/errors/increase_replication_factor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bulk_operations(x_amz_target: XAmzTargetListBulkOperationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBulkOperationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists bulk operations that started within the past 90 days for the current Amazon Web Services account and Amazon Web Services Region, with the most recent operations first. Results are paginated. Use the NextToken parameter to retrieve additional results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.list_bulk_operations(
    XAmzTargetListBulkOperations.DYNAMO_DB_20120810_LIST_BULK_OPERATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBulkOperationsErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.list_bulk_operations(
    XAmzTargetListBulkOperations.DYNAMO_DB_20120810_LIST_BULK_OPERATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBulkOperationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBulkOperationsOrStr](amazon_dynamodb/models/enums/x_amz_target_list_bulk_operations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListBulkOperationsErrorBody](amazon_dynamodb/errors/list_bulk_operations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBulkOperationsErrorBody](amazon_dynamodb/errors/list_bulk_operations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 421 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, QueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You must provide the name of the partition key attribute and a single value for that attribute. Query returns all items with that partition key value. Optionally, you can provide a sort key attribute and use a comparison operator to refine the search results. Use the KeyConditionExpression parameter to provide a specific value for the partition key. The Query operation will return all of the items from the table or index with that partition key value. You can optionally narrow the scope of the Query operation by specifying a sort key value and a comparison operator in KeyConditionExpression. To further refine the Query results, you can optionally provide a FilterExpression. A FilterExpression determines which items within the results should be returned to you. All of the other results are discarded. A Query operation always returns a result set. If no matching items are found, the result set will be empty. Queries that do not return results consume the minimum number of read capacity units for that type of read operation. DynamoDB calculates the number of read capacity units consumed based on item size, not on the amount of data that is returned to an application. The number of cap

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.query(XAmzTargetQuery.DYNAMO_DB_20120810_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.query(XAmzTargetQuery.DYNAMO_DB_20120810_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetQueryOrStr](amazon_dynamodb/models/enums/x_amz_target_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [QueryErrorBody](amazon_dynamodb/errors/query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[QueryErrorBody](amazon_dynamodb/errors/query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_node(x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootNodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reboots a single node of a DAX cluster. The reboot action takes place as soon as possible. During the reboot, the node status is set to REBOOTING. RebootNode restarts the DAX engine process and does not remove the contents of the cache.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.reboot_node(XAmzTargetRebootNode.AMAZON_DAXV3_REBOOT_NODE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootNodeErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.reboot_node(XAmzTargetRebootNode.AMAZON_DAXV3_REBOOT_NODE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootNodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootNodeOrStr](amazon_dynamodb/models/enums/x_amz_target_reboot_node.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [RebootNodeErrorBody](amazon_dynamodb/errors/reboot_node_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootNodeErrorBody](amazon_dynamodb/errors/reboot_node_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def scan(x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The Scan operation returns one or more items and item attributes by accessing every item in a table or a secondary index. To have DynamoDB return fewer items, you can provide a FilterExpression operation. If the total size of scanned items exceeds the maximum dataset size limit of 1 MB, the scan completes and results are returned to the user. The LastEvaluatedKey value is also returned and the requestor can use the LastEvaluatedKey to continue the scan in a subsequent operation. Each scan response also includes number of items that were scanned (ScannedCount) as part of the request. If using a FilterExpression, a scan result can result in no items meeting the criteria and the Count will result in zero. If you did not use a FilterExpression in the scan request, then Count is the same as ScannedCount. Count and ScannedCount only return the count of items specific to a single scan request and, unless the table is less than 1MB, do not represent the total number of items in the table. A single Scan operation first reads up to the maximum number of items set (if using the Limit parameter) or a maximum of 1 MB of data and then applies any filtering to the results if a FilterExpression is

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.scan(XAmzTargetScan.DYNAMO_DB_20120810_SCAN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScanErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.scan(XAmzTargetScan.DYNAMO_DB_20120810_SCAN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetScanOrStr](amazon_dynamodb/models/enums/x_amz_target_scan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ScanErrorBody](amazon_dynamodb/errors/scan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ScanErrorBody](amazon_dynamodb/errors/scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def transact_get_items(x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TransactGetItemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

TransactGetItems is a synchronous operation that atomically retrieves multiple items from one or more tables (but not from indexes) in a single account and Region. A TransactGetItems call can contain up to 100 TransactGetItem objects, each of which contains a Get structure that specifies an item to retrieve from a table in the account and Region. A call to TransactGetItems cannot retrieve items from tables in more than one Amazon Web Services account or Region. The aggregate size of the items in the transaction cannot exceed 4 MB. DynamoDB rejects the entire TransactGetItems request if any of the following is true: A conflicting operation is in the process of updating an item to be read. There is insufficient provisioned capacity for the transaction to be completed. There is a user error, such as an invalid data format. The aggregate size of the items in the transaction exceeded 4 MB.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.transact_get_items(
    XAmzTargetTransactGetItems.DYNAMO_DB_20120810_TRANSACT_GET_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactGetItemsErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.transact_get_items(
    XAmzTargetTransactGetItems.DYNAMO_DB_20120810_TRANSACT_GET_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactGetItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTransactGetItemsOrStr](amazon_dynamodb/models/enums/x_amz_target_transact_get_items.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [TransactGetItemsErrorBody](amazon_dynamodb/errors/transact_get_items_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TransactGetItemsErrorBody](amazon_dynamodb/errors/transact_get_items_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def transact_write_items(x_amz_target: XAmzTargetTransactWriteItemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TransactWriteItemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

TransactWriteItems is a synchronous write operation that groups up to 100 action requests. These actions can target items in different tables, but not in different Amazon Web Services accounts or Regions, and no two actions can target the same item. For example, you cannot both ConditionCheck and Update the same item. The aggregate size of the items in the transaction cannot exceed 4 MB. The actions are completed atomically so that either all of them succeed, or all of them fail. They are defined by the following objects: Put — Initiates a PutItem operation to write a new item. This structure specifies the primary key of the item to be written, the name of the table to write it in, an optional condition expression that must be satisfied for the write to succeed, a list of the item's attributes, and a field indicating whether to retrieve the item's attributes if the condition is not met. Update — Initiates an UpdateItem operation to update an existing item. This structure specifies the primary key of the item to be updated, the name of the table where it resides, an optional condition expression that must be satisfied for the update to succeed, an expression that defines one or more

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bulk_operation.with_raw_response.transact_write_items(
    XAmzTargetTransactWriteItems.DYNAMO_DB_20120810_TRANSACT_WRITE_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactWriteItemsErrorBody
```

**Async**

```python
result = await async_client.bulk_operation.with_raw_response.transact_write_items(
    XAmzTargetTransactWriteItems.DYNAMO_DB_20120810_TRANSACT_WRITE_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactWriteItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTransactWriteItemsOrStr](amazon_dynamodb/models/enums/x_amz_target_transact_write_items.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [TransactWriteItemsErrorBody](amazon_dynamodb/errors/transact_write_items_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TransactWriteItemsErrorBody](amazon_dynamodb/errors/transact_write_items_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClusterApi

> Source: [ClusterApi](amazon_dynamodb/apis/cluster_api.py)

<details>
<summary><code>def create_cluster(x_amz_target: XAmzTargetAmazonDynamoDbClusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a DAX cluster. All nodes in the cluster run the same DAX caching software.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.create_cluster(
    XAmzTargetAmazonDynamoDbClusterApi.AMAZON_DAXV3_CREATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.create_cluster(
    XAmzTargetAmazonDynamoDbClusterApi.AMAZON_DAXV3_CREATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbClusterApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_cluster_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [CreateClusterErrorBody](amazon_dynamodb/errors/create_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateClusterErrorBody](amazon_dynamodb/errors/create_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cluster(x_amz_target: XAmzTargetDeleteClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously provisioned DAX cluster. DeleteCluster deletes all associated nodes, node endpoints and the DAX cluster itself. When you receive a successful response from this action, DAX immediately begins deleting the cluster; you cannot cancel or revert this action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.delete_cluster(XAmzTargetDeleteCluster.AMAZON_DAXV3_DELETE_CLUSTER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.delete_cluster(
    XAmzTargetDeleteCluster.AMAZON_DAXV3_DELETE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteClusterOrStr](amazon_dynamodb/models/enums/x_amz_target_delete_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DeleteClusterErrorBody](amazon_dynamodb/errors/delete_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteClusterErrorBody](amazon_dynamodb/errors/delete_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_clusters(x_amz_target: XAmzTargetDescribeClustersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeClustersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about all provisioned DAX clusters if no cluster identifier is specified, or about a specific DAX cluster if a cluster identifier is supplied. If the cluster is in the CREATING state, only cluster level information will be displayed until all of the nodes are successfully provisioned. If the cluster is in the DELETING state, only cluster level information will be displayed. If nodes are currently being added to the DAX cluster, node endpoint information and creation time for the additional nodes will not be displayed until they are completely provisioned. When the DAX cluster state is available, the cluster is ready for use. If nodes are currently being removed from the DAX cluster, no endpoint information for the removed nodes is displayed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.describe_clusters(
    XAmzTargetDescribeClusters.AMAZON_DAXV3_DESCRIBE_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClustersErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.describe_clusters(
    XAmzTargetDescribeClusters.AMAZON_DAXV3_DESCRIBE_CLUSTERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeClustersOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_clusters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeClustersErrorBody](amazon_dynamodb/errors/describe_clusters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeClustersErrorBody](amazon_dynamodb/errors/describe_clusters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cluster(x_amz_target: XAmzTargetUpdateClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the settings for a DAX cluster. You can use this action to change one or more cluster configuration parameters by specifying the parameters and the new values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cluster_api.with_raw_response.update_cluster(XAmzTargetUpdateCluster.AMAZON_DAXV3_UPDATE_CLUSTER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterErrorBody
```

**Async**

```python
result = await async_client.cluster_api.with_raw_response.update_cluster(
    XAmzTargetUpdateCluster.AMAZON_DAXV3_UPDATE_CLUSTER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateClusterOrStr](amazon_dynamodb/models/enums/x_amz_target_update_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateClusterErrorBody](amazon_dynamodb/errors/update_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateClusterErrorBody](amazon_dynamodb/errors/update_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContributorInsights

> Source: [ContributorInsights](amazon_dynamodb/apis/contributor_insights.py)

<details>
<summary><code>def describe_contributor_insights(x_amz_target: XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeContributorInsightsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about contributor insights for a given table or global secondary index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contributor_insights.with_raw_response.describe_contributor_insights(
    XAmzTargetAmazonDynamoDbContributorInsightsApi.DYNAMO_DB_20120810_DESCRIBE_CONTRIBUTOR_INSIGHTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContributorInsightsErrorBody
```

**Async**

```python
result = await async_client.contributor_insights.with_raw_response.describe_contributor_insights(
    XAmzTargetAmazonDynamoDbContributorInsightsApi.DYNAMO_DB_20120810_DESCRIBE_CONTRIBUTOR_INSIGHTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeContributorInsightsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbContributorInsightsApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_contributor_insights_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeContributorInsightsErrorBody](amazon_dynamodb/errors/describe_contributor_insights_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeContributorInsightsErrorBody](amazon_dynamodb/errors/describe_contributor_insights_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contributor_insights(x_amz_target: XAmzTargetListContributorInsightsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContributorInsightsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of ContributorInsightsSummary for a table and all its global secondary indexes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contributor_insights.with_raw_response.list_contributor_insights(
    XAmzTargetListContributorInsights.DYNAMO_DB_20120810_LIST_CONTRIBUTOR_INSIGHTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContributorInsightsErrorBody
```

**Async**

```python
result = await async_client.contributor_insights.with_raw_response.list_contributor_insights(
    XAmzTargetListContributorInsights.DYNAMO_DB_20120810_LIST_CONTRIBUTOR_INSIGHTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContributorInsightsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContributorInsightsOrStr](amazon_dynamodb/models/enums/x_amz_target_list_contributor_insights.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListContributorInsightsErrorBody](amazon_dynamodb/errors/list_contributor_insights_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContributorInsightsErrorBody](amazon_dynamodb/errors/list_contributor_insights_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contributor_insights(x_amz_target: XAmzTargetUpdateContributorInsightsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateContributorInsightsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status for contributor insights for a specific table or index. CloudWatch Contributor Insights for DynamoDB graphs display the partition key and (if applicable) sort key of frequently accessed items and frequently throttled items in plaintext. If you require the use of Amazon Web Services Key Management Service (KMS) to encrypt this table’s partition key and sort key data with an Amazon Web Services managed key or customer managed key, you should not enable CloudWatch Contributor Insights for DynamoDB for this table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contributor_insights.with_raw_response.update_contributor_insights(
    XAmzTargetUpdateContributorInsights.DYNAMO_DB_20120810_UPDATE_CONTRIBUTOR_INSIGHTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContributorInsightsErrorBody
```

**Async**

```python
result = await async_client.contributor_insights.with_raw_response.update_contributor_insights(
    XAmzTargetUpdateContributorInsights.DYNAMO_DB_20120810_UPDATE_CONTRIBUTOR_INSIGHTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContributorInsightsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContributorInsightsOrStr](amazon_dynamodb/models/enums/x_amz_target_update_contributor_insights.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateContributorInsightsErrorBody](amazon_dynamodb/errors/update_contributor_insights_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateContributorInsightsErrorBody](amazon_dynamodb/errors/update_contributor_insights_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ExportsImports

> Source: [ExportsImports](amazon_dynamodb/apis/exports_imports.py)

<details>
<summary><code>def describe_export(x_amz_target: XAmzTargetDescribeExportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes an existing table export.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exports_imports.with_raw_response.describe_export(
    XAmzTargetDescribeExport.DYNAMO_DB_20120810_DESCRIBE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExportErrorBody
```

**Async**

```python
result = await async_client.exports_imports.with_raw_response.describe_export(
    XAmzTargetDescribeExport.DYNAMO_DB_20120810_DESCRIBE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeExportOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_export.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeExportErrorBody](amazon_dynamodb/errors/describe_export_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeExportErrorBody](amazon_dynamodb/errors/describe_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_import(x_amz_target: XAmzTargetDescribeImportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents the properties of the import.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exports_imports.with_raw_response.describe_import(
    XAmzTargetDescribeImport.DYNAMO_DB_20120810_DESCRIBE_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImportErrorBody
```

**Async**

```python
result = await async_client.exports_imports.with_raw_response.describe_import(
    XAmzTargetDescribeImport.DYNAMO_DB_20120810_DESCRIBE_IMPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImportOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_import.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeImportErrorBody](amazon_dynamodb/errors/describe_import_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImportErrorBody](amazon_dynamodb/errors/describe_import_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_table_to_point_in_time(x_amz_target: XAmzTargetAmazonDynamoDbExportsImportsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportTableToPointInTimeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports table data to an S3 bucket. The table must have point in time recovery enabled, and you can export data from any time within the point in time recovery window.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exports_imports.with_raw_response.export_table_to_point_in_time(
    XAmzTargetAmazonDynamoDbExportsImportsApi.DYNAMO_DB_20120810_EXPORT_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportTableToPointInTimeErrorBody
```

**Async**

```python
result = await async_client.exports_imports.with_raw_response.export_table_to_point_in_time(
    XAmzTargetAmazonDynamoDbExportsImportsApi.DYNAMO_DB_20120810_EXPORT_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportTableToPointInTimeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbExportsImportsApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_exports_imports_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ExportTableToPointInTimeErrorBody](amazon_dynamodb/errors/export_table_to_point_in_time_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportTableToPointInTimeErrorBody](amazon_dynamodb/errors/export_table_to_point_in_time_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_table(x_amz_target: XAmzTargetImportTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports table data from an S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exports_imports.with_raw_response.import_table(XAmzTargetImportTable.DYNAMO_DB_20120810_IMPORT_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportTableErrorBody
```

**Async**

```python
result = await async_client.exports_imports.with_raw_response.import_table(
    XAmzTargetImportTable.DYNAMO_DB_20120810_IMPORT_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportTableOrStr](amazon_dynamodb/models/enums/x_amz_target_import_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ImportTableErrorBody](amazon_dynamodb/errors/import_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportTableErrorBody](amazon_dynamodb/errors/import_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_exports(x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListExportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists completed exports within the past 90 days, in reverse alphanumeric order of ExportArn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exports_imports.with_raw_response.list_exports(XAmzTargetListExports.DYNAMO_DB_20120810_LIST_EXPORTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExportsErrorBody
```

**Async**

```python
result = await async_client.exports_imports.with_raw_response.list_exports(
    XAmzTargetListExports.DYNAMO_DB_20120810_LIST_EXPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListExportsOrStr](amazon_dynamodb/models/enums/x_amz_target_list_exports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListExportsErrorBody](amazon_dynamodb/errors/list_exports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListExportsErrorBody](amazon_dynamodb/errors/list_exports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_imports(x_amz_target: XAmzTargetListImportsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListImportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists completed imports within the past 90 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exports_imports.with_raw_response.list_imports(XAmzTargetListImports.DYNAMO_DB_20120810_LIST_IMPORTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImportsErrorBody
```

**Async**

```python
result = await async_client.exports_imports.with_raw_response.list_imports(
    XAmzTargetListImports.DYNAMO_DB_20120810_LIST_IMPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListImportsOrStr](amazon_dynamodb/models/enums/x_amz_target_list_imports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListImportsErrorBody](amazon_dynamodb/errors/list_imports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListImportsErrorBody](amazon_dynamodb/errors/list_imports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GlobalTables

> Source: [GlobalTables](amazon_dynamodb/apis/global_tables.py)

<details>
<summary><code>def create_global_table(x_amz_target: XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGlobalTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a global table from an existing table. A global table creates a replication relationship between two or more DynamoDB tables with the same table name in the provided Regions. This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you want to add a new replica table to a global table, each of the following conditions must be true: The table must have the same primary key as all of the other replicas. The table must have the same name as all of the other replicas. The table must have DynamoDB Streams enabled, with the stream containing both the new and the old images of the item. None of the replica tables in the global table can contain any data. If global secondary indexes are specified, then

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_tables.with_raw_response.create_global_table(
    XAmzTargetAmazonDynamoDbGlobalTablesApi.DYNAMO_DB_20120810_CREATE_GLOBAL_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalTableErrorBody
```

**Async**

```python
result = await async_client.global_tables.with_raw_response.create_global_table(
    XAmzTargetAmazonDynamoDbGlobalTablesApi.DYNAMO_DB_20120810_CREATE_GLOBAL_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlobalTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbGlobalTablesApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_global_tables_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [CreateGlobalTableErrorBody](amazon_dynamodb/errors/create_global_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGlobalTableErrorBody](amazon_dynamodb/errors/create_global_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_global_table(x_amz_target: XAmzTargetDescribeGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGlobalTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the specified global table. This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_tables.with_raw_response.describe_global_table(
    XAmzTargetDescribeGlobalTable.DYNAMO_DB_20120810_DESCRIBE_GLOBAL_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalTableErrorBody
```

**Async**

```python
result = await async_client.global_tables.with_raw_response.describe_global_table(
    XAmzTargetDescribeGlobalTable.DYNAMO_DB_20120810_DESCRIBE_GLOBAL_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGlobalTableOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_global_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeGlobalTableErrorBody](amazon_dynamodb/errors/describe_global_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGlobalTableErrorBody](amazon_dynamodb/errors/describe_global_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_global_table_settings(x_amz_target: XAmzTargetDescribeGlobalTableSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeGlobalTableSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes Region-specific settings for a global table. This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_tables.with_raw_response.describe_global_table_settings(
    XAmzTargetDescribeGlobalTableSettings.DYNAMO_DB_20120810_DESCRIBE_GLOBAL_TABLE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalTableSettingsErrorBody
```

**Async**

```python
result = await async_client.global_tables.with_raw_response.describe_global_table_settings(
    XAmzTargetDescribeGlobalTableSettings.DYNAMO_DB_20120810_DESCRIBE_GLOBAL_TABLE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeGlobalTableSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGlobalTableSettingsOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_global_table_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeGlobalTableSettingsErrorBody](amazon_dynamodb/errors/describe_global_table_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeGlobalTableSettingsErrorBody](amazon_dynamodb/errors/describe_global_table_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_global_tables(x_amz_target: XAmzTargetListGlobalTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGlobalTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all global tables that have a replica in the specified Region. This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_tables.with_raw_response.list_global_tables(
    XAmzTargetListGlobalTables.DYNAMO_DB_20120810_LIST_GLOBAL_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGlobalTablesErrorBody
```

**Async**

```python
result = await async_client.global_tables.with_raw_response.list_global_tables(
    XAmzTargetListGlobalTables.DYNAMO_DB_20120810_LIST_GLOBAL_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGlobalTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGlobalTablesOrStr](amazon_dynamodb/models/enums/x_amz_target_list_global_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListGlobalTablesErrorBody](amazon_dynamodb/errors/list_global_tables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGlobalTablesErrorBody](amazon_dynamodb/errors/list_global_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_global_table(x_amz_target: XAmzTargetUpdateGlobalTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGlobalTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or removes replicas in the specified global table. The global table must already exist to be able to use this operation. Any replica to be added must be empty, have the same name as the global table, have the same key schema, have DynamoDB Streams enabled, and have the same provisioned and maximum write capacity units. This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables. If you are using global tables Version 2019.11.21 (Current) you can use UpdateTable instead. Although you can use UpdateGlobalTable to add replicas and remove replicas in a single request, for simplicity we recommend that you issue separate requests for adding or removing replicas. If global secondary indexes are specified, then t

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_tables.with_raw_response.update_global_table(
    XAmzTargetUpdateGlobalTable.DYNAMO_DB_20120810_UPDATE_GLOBAL_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlobalTableErrorBody
```

**Async**

```python
result = await async_client.global_tables.with_raw_response.update_global_table(
    XAmzTargetUpdateGlobalTable.DYNAMO_DB_20120810_UPDATE_GLOBAL_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlobalTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGlobalTableOrStr](amazon_dynamodb/models/enums/x_amz_target_update_global_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateGlobalTableErrorBody](amazon_dynamodb/errors/update_global_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGlobalTableErrorBody](amazon_dynamodb/errors/update_global_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_global_table_settings(x_amz_target: XAmzTargetUpdateGlobalTableSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGlobalTableSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates settings for a global table. This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use Global Tables version 2019.11.21 (Current) when possible, because it provides greater flexibility, higher efficiency, and consumes less write capacity than 2017.11.29 (Legacy). To determine which version you're using, see Determining the global table version you are using. To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see Upgrading global tables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.global_tables.with_raw_response.update_global_table_settings(
    XAmzTargetUpdateGlobalTableSettings.DYNAMO_DB_20120810_UPDATE_GLOBAL_TABLE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlobalTableSettingsErrorBody
```

**Async**

```python
result = await async_client.global_tables.with_raw_response.update_global_table_settings(
    XAmzTargetUpdateGlobalTableSettings.DYNAMO_DB_20120810_UPDATE_GLOBAL_TABLE_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlobalTableSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGlobalTableSettingsOrStr](amazon_dynamodb/models/enums/x_amz_target_update_global_table_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateGlobalTableSettingsErrorBody](amazon_dynamodb/errors/update_global_table_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGlobalTableSettingsErrorBody](amazon_dynamodb/errors/update_global_table_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Items

> Source: [Items](amazon_dynamodb/apis/items.py)

<details>
<summary><code>def batch_get_item2(x_amz_target: XAmzTargetBatchGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetItem2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The BatchGetItem operation returns the attributes of one or more items from one or more tables. You identify requested items by primary key. A single operation can retrieve up to 16 MB of data, which can contain as many as 100 items. BatchGetItem returns a partial result if the response size limit is exceeded, the table's provisioned throughput is exceeded, more than 1MB per partition is requested, or an internal processing failure occurs. If a partial result is returned, the operation returns a value for UnprocessedKeys. You can use this value to retry the operation starting with the next item to get. If you request more than 100 items, BatchGetItem returns a ValidationException with the message "Too many items requested for the BatchGetItem call." For example, if you ask to retrieve 100 items, but each individual item is 300 KB in size, the system returns 52 items (so as not to exceed the 16 MB limit). It also returns an appropriate UnprocessedKeys value so you can get the next page of results. If desired, your application can include its own logic to assemble the pages of results into one dataset. If none of the items can be processed due to insufficient provisioned throughput o

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.batch_get_item2(XAmzTargetBatchGetItem.DYNAMO_DB_20120810_BATCH_GET_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetItem2ErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.batch_get_item2(
    XAmzTargetBatchGetItem.DYNAMO_DB_20120810_BATCH_GET_ITEM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetItem2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetItemOrStr](amazon_dynamodb/models/enums/x_amz_target_batch_get_item.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [BatchGetItem2ErrorBody](amazon_dynamodb/errors/batch_get_item2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetItem2ErrorBody](amazon_dynamodb/errors/batch_get_item2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_item(x_amz_target: XAmzTargetDeleteItemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a single item in a table by primary key. You can perform a conditional delete operation that deletes the item if it exists, or if it has an expected attribute value. In addition to deleting an item, you can also return the item's attribute values in the same operation, using the ReturnValues parameter. Unless you specify conditions, the DeleteItem is an idempotent operation; running it multiple times on the same item or attribute does not result in an error response. Conditional deletes are useful for deleting items only if specific conditions are met. If those conditions are met, DynamoDB performs the delete. Otherwise, the item is not deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.delete_item(XAmzTargetDeleteItem.DYNAMO_DB_20120810_DELETE_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.delete_item(XAmzTargetDeleteItem.DYNAMO_DB_20120810_DELETE_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteItemOrStr](amazon_dynamodb/models/enums/x_amz_target_delete_item.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DeleteItemErrorBody](amazon_dynamodb/errors/delete_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteItemErrorBody](amazon_dynamodb/errors/delete_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_item(x_amz_target: XAmzTargetGetItemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The GetItem operation returns a set of attributes for the item with the given primary key. If there is no matching item, GetItem does not return any data and there will be no Item element in the response. GetItem provides an eventually consistent read by default. If your application requires a strongly consistent read, set ConsistentRead to true. Although a strongly consistent read might take more time than an eventually consistent read, it always returns the last updated value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.get_item(XAmzTargetGetItem.DYNAMO_DB_20120810_GET_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.get_item(XAmzTargetGetItem.DYNAMO_DB_20120810_GET_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetItemOrStr](amazon_dynamodb/models/enums/x_amz_target_get_item.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [GetItemErrorBody](amazon_dynamodb/errors/get_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetItemErrorBody](amazon_dynamodb/errors/get_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_item(x_amz_target: XAmzTargetPutItemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new item, or replaces an old item with a new item. If an item that has the same primary key as the new item already exists in the specified table, the new item completely replaces the existing item. You can perform a conditional put operation (add a new item if one with the specified primary key doesn't exist), or replace an existing item if it has certain attribute values. You can return the item's attribute values in the same operation, using the ReturnValues parameter. When you add an item, the primary key attributes are the only required attributes. Empty String and Binary attribute values are allowed. Attribute values of type String and Binary must have a length greater than zero if the attribute is used as a key attribute for a table or index. Set type attributes cannot be empty. Invalid Requests with empty values will be rejected with a ValidationException exception. To prevent a new item from replacing an existing item, use a conditional expression that contains the attribute_not_exists function with the name of the attribute being used as the partition key for the table. Since every record must contain that attribute, the attribute_not_exists function will only s

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.put_item(XAmzTargetPutItem.DYNAMO_DB_20120810_PUT_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.put_item(XAmzTargetPutItem.DYNAMO_DB_20120810_PUT_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutItemOrStr](amazon_dynamodb/models/enums/x_amz_target_put_item.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [PutItemErrorBody](amazon_dynamodb/errors/put_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutItemErrorBody](amazon_dynamodb/errors/put_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_item(x_amz_target: XAmzTargetUpdateItemOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Edits an existing item's attributes, or adds a new item to the table if it does not already exist. You can put, delete, or add attribute values. You can also perform a conditional update on an existing item (insert a new attribute name-value pair if it doesn't exist, or replace an existing name-value pair if it has certain expected attribute values). You can also return the item's attribute values in the same UpdateItem operation using the ReturnValues parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.update_item(XAmzTargetUpdateItem.DYNAMO_DB_20120810_UPDATE_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.update_item(XAmzTargetUpdateItem.DYNAMO_DB_20120810_UPDATE_ITEM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateItemOrStr](amazon_dynamodb/models/enums/x_amz_target_update_item.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateItemErrorBody](amazon_dynamodb/errors/update_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateItemErrorBody](amazon_dynamodb/errors/update_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_dynamodb/apis/operations.py)

<details>
<summary><code>def decrease_replication_factor2(x_amz_target: XAmzTargetDecreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DecreaseReplicationFactor2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more nodes from a DAX cluster. You cannot use DecreaseReplicationFactor to remove the last node in a DAX cluster. If you need to do this, use DeleteCluster instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.decrease_replication_factor2(
    XAmzTargetDecreaseReplicationFactor.AMAZON_DAXV3_DECREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseReplicationFactor2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.decrease_replication_factor2(
    XAmzTargetDecreaseReplicationFactor.AMAZON_DAXV3_DECREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DecreaseReplicationFactor2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDecreaseReplicationFactorOrStr](amazon_dynamodb/models/enums/x_amz_target_decrease_replication_factor.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DecreaseReplicationFactor2ErrorBody](amazon_dynamodb/errors/decrease_replication_factor2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DecreaseReplicationFactor2ErrorBody](amazon_dynamodb/errors/decrease_replication_factor2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_default_parameters(x_amz_target: XAmzTargetDescribeDefaultParametersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDefaultParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the default system parameter information for the DAX caching software.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_default_parameters(
    XAmzTargetDescribeDefaultParameters.AMAZON_DAXV3_DESCRIBE_DEFAULT_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDefaultParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_default_parameters(
    XAmzTargetDescribeDefaultParameters.AMAZON_DAXV3_DESCRIBE_DEFAULT_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDefaultParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDefaultParametersOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_default_parameters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeDefaultParametersErrorBody](amazon_dynamodb/errors/describe_default_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDefaultParametersErrorBody](amazon_dynamodb/errors/describe_default_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events(x_amz_target: XAmzTargetDescribeEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns events related to DAX clusters and parameter groups. You can obtain events specific to a particular DAX cluster or parameter group by providing the name as a parameter. By default, only the events occurring within the last 24 hours are returned; however, you can retrieve up to 14 days' worth of events if necessary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_events(XAmzTargetDescribeEvents.AMAZON_DAXV3_DESCRIBE_EVENTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_events(
    XAmzTargetDescribeEvents.AMAZON_DAXV3_DESCRIBE_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventsOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeEventsErrorBody](amazon_dynamodb/errors/describe_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventsErrorBody](amazon_dynamodb/errors/describe_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_parameters(x_amz_target: XAmzTargetDescribeParametersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the detailed parameter list for a particular parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_parameters(
    XAmzTargetDescribeParameters.AMAZON_DAXV3_DESCRIBE_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_parameters(
    XAmzTargetDescribeParameters.AMAZON_DAXV3_DESCRIBE_PARAMETERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeParametersOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_parameters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeParametersErrorBody](amazon_dynamodb/errors/describe_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeParametersErrorBody](amazon_dynamodb/errors/describe_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stream(x_amz_target: XAmzTargetDescribeStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a stream, including the current status of the stream, its Amazon Resource Name (ARN), the composition of its shards, and its corresponding DynamoDB table. You can call DescribeStream at a maximum rate of 10 times per second. Each shard in the stream has a SequenceNumberRange associated with it. If the SequenceNumberRange has a StartingSequenceNumber but no EndingSequenceNumber, then the shard is still open (able to receive more stream records). If both StartingSequenceNumber and EndingSequenceNumber are present, then that shard is closed and can no longer receive more data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_stream(
    XAmzTargetDescribeStream.DYNAMO_DB_STREAMS_20120810_DESCRIBE_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_stream(
    XAmzTargetDescribeStream.DYNAMO_DB_STREAMS_20120810_DESCRIBE_STREAM
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeStreamOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeStreamErrorBody](amazon_dynamodb/errors/describe_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeStreamErrorBody](amazon_dynamodb/errors/describe_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_records(x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the stream records from a given shard. Specify a shard iterator using the ShardIterator parameter. The shard iterator specifies the position in the shard from which you want to start reading stream records sequentially. If there are no stream records available in the portion of the shard that the iterator points to, GetRecords returns an empty list. Note that it might take multiple calls to get to a portion of the shard that contains stream records. GetRecords can retrieve a maximum of 1 MB of data or 1000 stream records, whichever comes first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_records(XAmzTargetGetRecords.DYNAMO_DB_STREAMS_20120810_GET_RECORDS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_records(
    XAmzTargetGetRecords.DYNAMO_DB_STREAMS_20120810_GET_RECORDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRecordsOrStr](amazon_dynamodb/models/enums/x_amz_target_get_records.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [GetRecordsErrorBody](amazon_dynamodb/errors/get_records_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRecordsErrorBody](amazon_dynamodb/errors/get_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_shard_iterator(x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetShardIteratorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a shard iterator. A shard iterator provides information about how to retrieve the stream records from within a shard. Use the shard iterator in a subsequent GetRecords request to read the stream records from the shard. A shard iterator expires 15 minutes after it is returned to the requester.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_shard_iterator(
    XAmzTargetGetShardIterator.DYNAMO_DB_STREAMS_20120810_GET_SHARD_ITERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetShardIteratorErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_shard_iterator(
    XAmzTargetGetShardIterator.DYNAMO_DB_STREAMS_20120810_GET_SHARD_ITERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetShardIteratorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetShardIteratorOrStr](amazon_dynamodb/models/enums/x_amz_target_get_shard_iterator.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [GetShardIteratorErrorBody](amazon_dynamodb/errors/get_shard_iterator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetShardIteratorErrorBody](amazon_dynamodb/errors/get_shard_iterator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def increase_replication_factor2(x_amz_target: XAmzTargetIncreaseReplicationFactorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, IncreaseReplicationFactor2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more nodes to a DAX cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.increase_replication_factor2(
    XAmzTargetIncreaseReplicationFactor.AMAZON_DAXV3_INCREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseReplicationFactor2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.increase_replication_factor2(
    XAmzTargetIncreaseReplicationFactor.AMAZON_DAXV3_INCREASE_REPLICATION_FACTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IncreaseReplicationFactor2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetIncreaseReplicationFactorOrStr](amazon_dynamodb/models/enums/x_amz_target_increase_replication_factor.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [IncreaseReplicationFactor2ErrorBody](amazon_dynamodb/errors/increase_replication_factor2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[IncreaseReplicationFactor2ErrorBody](amazon_dynamodb/errors/increase_replication_factor2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_streams(x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of stream ARNs associated with the current account and endpoint. If the TableName parameter is present, then ListStreams will return only the streams ARNs for that table. You can call ListStreams at a maximum rate of 5 times per second.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_streams(XAmzTargetListStreams.DYNAMO_DB_STREAMS_20120810_LIST_STREAMS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_streams(
    XAmzTargetListStreams.DYNAMO_DB_STREAMS_20120810_LIST_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListStreamsOrStr](amazon_dynamodb/models/enums/x_amz_target_list_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListStreamsErrorBody](amazon_dynamodb/errors/list_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStreamsErrorBody](amazon_dynamodb/errors/list_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_node2(x_amz_target: XAmzTargetRebootNodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootNode2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reboots a single node of a DAX cluster. The reboot action takes place as soon as possible. During the reboot, the node status is set to REBOOTING. RebootNode restarts the DAX engine process and does not remove the contents of the cache.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reboot_node2(XAmzTargetRebootNode.AMAZON_DAXV3_REBOOT_NODE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootNode2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reboot_node2(XAmzTargetRebootNode.AMAZON_DAXV3_REBOOT_NODE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootNode2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRebootNodeOrStr](amazon_dynamodb/models/enums/x_amz_target_reboot_node.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [RebootNode2ErrorBody](amazon_dynamodb/errors/reboot_node2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootNode2ErrorBody](amazon_dynamodb/errors/reboot_node2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_vectors(x_amz_target: XAmzTargetSearchVectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SearchVectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs a vector similarity search on a vector index associated with an Amazon DynamoDB table, and returns the most similar items sorted by similarity score based on the distance function configured for the index. Score interpretation depends on the distance function: COSINE - Returns the items with the k smallest scores. Scores range from 0 (identical) to 2 (opposite). Lower scores indicate higher similarity. EUCLIDEAN - Returns the items with the k smallest scores. Scores represent the Euclidean distance between vectors. Lower scores indicate higher similarity. DOT_PRODUCT - Returns the items with the k highest scores. Higher scores indicate higher similarity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_vectors(XAmzTargetSearchVectors.DYNAMO_DB_20120810_SEARCH_VECTORS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchVectorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_vectors(
    XAmzTargetSearchVectors.DYNAMO_DB_20120810_SEARCH_VECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchVectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSearchVectorsOrStr](amazon_dynamodb/models/enums/x_amz_target_search_vectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [SearchVectorsErrorBody](amazon_dynamodb/errors/search_vectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SearchVectorsErrorBody](amazon_dynamodb/errors/search_vectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_bulk_put_items(x_amz_target: XAmzTargetStartBulkPutItemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartBulkPutItemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous bulk operation that reads items from Amazon S3 and writes them to an existing DynamoDB table, so you can efficiently load or migrate large datasets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_bulk_put_items(
    XAmzTargetStartBulkPutItems.DYNAMO_DB_20120810_START_BULK_PUT_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBulkPutItemsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_bulk_put_items(
    XAmzTargetStartBulkPutItems.DYNAMO_DB_20120810_START_BULK_PUT_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBulkPutItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartBulkPutItemsOrStr](amazon_dynamodb/models/enums/x_amz_target_start_bulk_put_items.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [StartBulkPutItemsErrorBody](amazon_dynamodb/errors/start_bulk_put_items_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartBulkPutItemsErrorBody](amazon_dynamodb/errors/start_bulk_put_items_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association of tags from an Amazon DynamoDB resource. You can call UntagResource up to five times per second, per account. UntagResource is an asynchronous operation. If you issue a ListTagsOfResource request immediately after an UntagResource request, DynamoDB might return your previous tag set, if there was one, or an empty tag set. This is because ListTagsOfResource uses an eventually consistent query, and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then try the ListTagsOfResource request again. The application or removal of tags using TagResource and UntagResource APIs is eventually consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.DYNAMO_DB_20120810_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.DYNAMO_DB_20120810_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_dynamodb/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_dynamodb/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_dynamodb/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ParameterGroupApi

> Source: [ParameterGroupApi](amazon_dynamodb/apis/parameter_group_api.py)

<details>
<summary><code>def create_parameter_group(x_amz_target: XAmzTargetAmazonDynamoDbParameterGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new parameter group. A parameter group is a collection of parameters that you apply to all of the nodes in a DAX cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.parameter_group_api.with_raw_response.create_parameter_group(
    XAmzTargetAmazonDynamoDbParameterGroupApi.AMAZON_DAXV3_CREATE_PARAMETER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateParameterGroupErrorBody
```

**Async**

```python
result = await async_client.parameter_group_api.with_raw_response.create_parameter_group(
    XAmzTargetAmazonDynamoDbParameterGroupApi.AMAZON_DAXV3_CREATE_PARAMETER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbParameterGroupApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_parameter_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [CreateParameterGroupErrorBody](amazon_dynamodb/errors/create_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateParameterGroupErrorBody](amazon_dynamodb/errors/create_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_parameter_group(x_amz_target: XAmzTargetDeleteParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified parameter group. You cannot delete a parameter group if it is associated with any DAX clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.parameter_group_api.with_raw_response.delete_parameter_group(
    XAmzTargetDeleteParameterGroup.AMAZON_DAXV3_DELETE_PARAMETER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteParameterGroupErrorBody
```

**Async**

```python
result = await async_client.parameter_group_api.with_raw_response.delete_parameter_group(
    XAmzTargetDeleteParameterGroup.AMAZON_DAXV3_DELETE_PARAMETER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteParameterGroupOrStr](amazon_dynamodb/models/enums/x_amz_target_delete_parameter_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DeleteParameterGroupErrorBody](amazon_dynamodb/errors/delete_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteParameterGroupErrorBody](amazon_dynamodb/errors/delete_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_parameter_groups(x_amz_target: XAmzTargetDescribeParameterGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeParameterGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of parameter group descriptions. If a parameter group name is specified, the list will contain only the descriptions for that group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.parameter_group_api.with_raw_response.describe_parameter_groups(
    XAmzTargetDescribeParameterGroups.AMAZON_DAXV3_DESCRIBE_PARAMETER_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeParameterGroupsErrorBody
```

**Async**

```python
result = await async_client.parameter_group_api.with_raw_response.describe_parameter_groups(
    XAmzTargetDescribeParameterGroups.AMAZON_DAXV3_DESCRIBE_PARAMETER_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeParameterGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeParameterGroupsOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_parameter_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeParameterGroupsErrorBody](amazon_dynamodb/errors/describe_parameter_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeParameterGroupsErrorBody](amazon_dynamodb/errors/describe_parameter_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_parameter_group(x_amz_target: XAmzTargetUpdateParameterGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a parameter group. You can modify up to 20 parameters in a single request by submitting a list parameter name and value pairs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.parameter_group_api.with_raw_response.update_parameter_group(
    XAmzTargetUpdateParameterGroup.AMAZON_DAXV3_UPDATE_PARAMETER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateParameterGroupErrorBody
```

**Async**

```python
result = await async_client.parameter_group_api.with_raw_response.update_parameter_group(
    XAmzTargetUpdateParameterGroup.AMAZON_DAXV3_UPDATE_PARAMETER_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateParameterGroupOrStr](amazon_dynamodb/models/enums/x_amz_target_update_parameter_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateParameterGroupErrorBody](amazon_dynamodb/errors/update_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateParameterGroupErrorBody](amazon_dynamodb/errors/update_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Queries

> Source: [Queries](amazon_dynamodb/apis/queries.py)

<details>
<summary><code>def execute_statement(x_amz_target: XAmzTargetAmazonDynamoDbQueriesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteStatementErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation allows you to perform reads and singleton writes on data stored in DynamoDB, using PartiQL. For PartiQL reads (SELECT statement), if the total number of processed items exceeds the maximum dataset size limit of 1 MB, the read stops and results are returned to the user as a LastEvaluatedKey value to continue the read in a subsequent operation. If the filter criteria in WHERE clause does not match any data, the read will return an empty result set. A single SELECT statement response can return up to the maximum number of items (if using the Limit parameter) or a maximum of 1 MB of data (and then apply any filtering to the results using WHERE clause). If LastEvaluatedKey is present in the response, you need to paginate the result set. If NextToken is present, you need to paginate the result set and include NextToken.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.queries.with_raw_response.execute_statement(
    XAmzTargetAmazonDynamoDbQueriesApi.DYNAMO_DB_20120810_EXECUTE_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteStatementErrorBody
```

**Async**

```python
result = await async_client.queries.with_raw_response.execute_statement(
    XAmzTargetAmazonDynamoDbQueriesApi.DYNAMO_DB_20120810_EXECUTE_STATEMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteStatementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbQueriesApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_queries_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ExecuteStatementErrorBody](amazon_dynamodb/errors/execute_statement_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteStatementErrorBody](amazon_dynamodb/errors/execute_statement_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_transaction(x_amz_target: XAmzTargetExecuteTransactionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteTransactionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL. The entire transaction must consist of either read statements or write statements, you cannot mix both in one transaction. The EXISTS function is an exception and can be used to check the condition of specific attributes of the item in a similar manner to ConditionCheck in the TransactWriteItems API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.queries.with_raw_response.execute_transaction(
    XAmzTargetExecuteTransaction.DYNAMO_DB_20120810_EXECUTE_TRANSACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteTransactionErrorBody
```

**Async**

```python
result = await async_client.queries.with_raw_response.execute_transaction(
    XAmzTargetExecuteTransaction.DYNAMO_DB_20120810_EXECUTE_TRANSACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteTransactionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExecuteTransactionOrStr](amazon_dynamodb/models/enums/x_amz_target_execute_transaction.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ExecuteTransactionErrorBody](amazon_dynamodb/errors/execute_transaction_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteTransactionErrorBody](amazon_dynamodb/errors/execute_transaction_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query2(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Query2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You must provide the name of the partition key attribute and a single value for that attribute. Query returns all items with that partition key value. Optionally, you can provide a sort key attribute and use a comparison operator to refine the search results. Use the KeyConditionExpression parameter to provide a specific value for the partition key. The Query operation will return all of the items from the table or index with that partition key value. You can optionally narrow the scope of the Query operation by specifying a sort key value and a comparison operator in KeyConditionExpression. To further refine the Query results, you can optionally provide a FilterExpression. A FilterExpression determines which items within the results should be returned to you. All of the other results are discarded. A Query operation always returns a result set. If no matching items are found, the result set will be empty. Queries that do not return results consume the minimum number of read capacity units for that type of read operation. DynamoDB calculates the number of read capacity units consumed based on item size, not on the amount of data that is returned to an application. The number of cap

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.queries.with_raw_response.query2(XAmzTargetQuery.DYNAMO_DB_20120810_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Query2ErrorBody
```

**Async**

```python
result = await async_client.queries.with_raw_response.query2(XAmzTargetQuery.DYNAMO_DB_20120810_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Query2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetQueryOrStr](amazon_dynamodb/models/enums/x_amz_target_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [Query2ErrorBody](amazon_dynamodb/errors/query2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Query2ErrorBody](amazon_dynamodb/errors/query2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def scan2(x_amz_target: XAmzTargetScanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Scan2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The Scan operation returns one or more items and item attributes by accessing every item in a table or a secondary index. To have DynamoDB return fewer items, you can provide a FilterExpression operation. If the total size of scanned items exceeds the maximum dataset size limit of 1 MB, the scan completes and results are returned to the user. The LastEvaluatedKey value is also returned and the requestor can use the LastEvaluatedKey to continue the scan in a subsequent operation. Each scan response also includes number of items that were scanned (ScannedCount) as part of the request. If using a FilterExpression, a scan result can result in no items meeting the criteria and the Count will result in zero. If you did not use a FilterExpression in the scan request, then Count is the same as ScannedCount. Count and ScannedCount only return the count of items specific to a single scan request and, unless the table is less than 1MB, do not represent the total number of items in the table. A single Scan operation first reads up to the maximum number of items set (if using the Limit parameter) or a maximum of 1 MB of data and then applies any filtering to the results if a FilterExpression is

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.queries.with_raw_response.scan2(XAmzTargetScan.DYNAMO_DB_20120810_SCAN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Scan2ErrorBody
```

**Async**

```python
result = await async_client.queries.with_raw_response.scan2(XAmzTargetScan.DYNAMO_DB_20120810_SCAN)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Scan2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetScanOrStr](amazon_dynamodb/models/enums/x_amz_target_scan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [Scan2ErrorBody](amazon_dynamodb/errors/scan2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Scan2ErrorBody](amazon_dynamodb/errors/scan2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourcePolicies

> Source: [ResourcePolicies](amazon_dynamodb/apis/resource_policies.py)

<details>
<summary><code>def delete_resource_policy(x_amz_target: XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource-based policy attached to the resource, which can be a table or stream. DeleteResourcePolicy is an idempotent operation; running it multiple times on the same resource doesn't result in an error response, unless you specify an ExpectedRevisionId, which will then return a PolicyNotFoundException. To make sure that you don't inadvertently lock yourself out of your own resources, the root principal in your Amazon Web Services account can perform DeleteResourcePolicy requests, even if your resource-based policy explicitly denies the root principal's access. DeleteResourcePolicy is an asynchronous operation. If you issue a GetResourcePolicy request immediately after running the DeleteResourcePolicy request, DynamoDB might still return the deleted policy. This is because the policy for your resource might not have been deleted yet. Wait for a few seconds, and then try the GetResourcePolicy request again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policies.with_raw_response.delete_resource_policy(
    XAmzTargetAmazonDynamoDbResourcePoliciesApi.DYNAMO_DB_20120810_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policies.with_raw_response.delete_resource_policy(
    XAmzTargetAmazonDynamoDbResourcePoliciesApi.DYNAMO_DB_20120810_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbResourcePoliciesApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_resource_policies_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DeleteResourcePolicyErrorBody](amazon_dynamodb/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_dynamodb/errors/delete_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource-based policy document attached to the resource, which can be a table or stream, in JSON format. GetResourcePolicy follows an eventually consistent model. The following list describes the outcomes when you issue the GetResourcePolicy request immediately after issuing another request: If you issue a GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return a PolicyNotFoundException. If you issue a GetResourcePolicyrequest immediately after a DeleteResourcePolicy request, DynamoDB might return the policy that was present before the deletion request. If you issue a GetResourcePolicy request immediately after a CreateTable request, which includes a resource-based policy, DynamoDB might return a ResourceNotFoundException or a PolicyNotFoundException. Because GetResourcePolicy uses an eventually consistent query, the metadata for your policy or table might not be available at that moment. Wait for a few seconds, and then retry the GetResourcePolicy request. After a GetResourcePolicy request returns a policy created using the PutResourcePolicy request, the policy will be applied in the authorization of requests to the resource. Beca

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policies.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.DYNAMO_DB_20120810_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policies.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.DYNAMO_DB_20120810_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourcePolicyOrStr](amazon_dynamodb/models/enums/x_amz_target_get_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [GetResourcePolicyErrorBody](amazon_dynamodb/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_dynamodb/errors/get_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a resource-based policy document to the resource, which can be a table or stream. When you attach a resource-based policy using this API, the policy application is eventually consistent . PutResourcePolicy is an idempotent operation; running it multiple times on the same resource using the same policy document will return the same revision ID. If you specify an ExpectedRevisionId that doesn't match the current policy's RevisionId, the PolicyNotFoundException will be returned. PutResourcePolicy is an asynchronous operation. If you issue a GetResourcePolicy request immediately after a PutResourcePolicy request, DynamoDB might return your previous policy, if there was one, or return the PolicyNotFoundException. This is because GetResourcePolicy uses an eventually consistent query, and the metadata for your policy or table might not be available at that moment. Wait for a few seconds, and then try the GetResourcePolicy request again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_policies.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.DYNAMO_DB_20120810_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.resource_policies.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.DYNAMO_DB_20120810_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourcePolicyOrStr](amazon_dynamodb/models/enums/x_amz_target_put_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [PutResourcePolicyErrorBody](amazon_dynamodb/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_dynamodb/errors/put_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StreamsKinesis

> Source: [StreamsKinesis](amazon_dynamodb/apis/streams_kinesis.py)

<details>
<summary><code>def describe_kinesis_streaming_destination(x_amz_target: XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeKinesisStreamingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the status of Kinesis streaming.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams_kinesis.with_raw_response.describe_kinesis_streaming_destination(
    XAmzTargetAmazonDynamoDbStreamsKinesisApi.DYNAMO_DB_20120810_DESCRIBE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKinesisStreamingDestinationErrorBody
```

**Async**

```python
result = await async_client.streams_kinesis.with_raw_response.describe_kinesis_streaming_destination(
    XAmzTargetAmazonDynamoDbStreamsKinesisApi.DYNAMO_DB_20120810_DESCRIBE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKinesisStreamingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbStreamsKinesisApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_streams_kinesis_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/describe_kinesis_streaming_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/describe_kinesis_streaming_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_kinesis_streaming_destination(x_amz_target: XAmzTargetDisableKinesisStreamingDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableKinesisStreamingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops replication from the DynamoDB table to the Kinesis data stream. This is done without deleting either of the resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams_kinesis.with_raw_response.disable_kinesis_streaming_destination(
    XAmzTargetDisableKinesisStreamingDestination.DYNAMO_DB_20120810_DISABLE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableKinesisStreamingDestinationErrorBody
```

**Async**

```python
result = await async_client.streams_kinesis.with_raw_response.disable_kinesis_streaming_destination(
    XAmzTargetDisableKinesisStreamingDestination.DYNAMO_DB_20120810_DISABLE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableKinesisStreamingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableKinesisStreamingDestinationOrStr](amazon_dynamodb/models/enums/x_amz_target_disable_kinesis_streaming_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DisableKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/disable_kinesis_streaming_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/disable_kinesis_streaming_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_kinesis_streaming_destination(x_amz_target: XAmzTargetEnableKinesisStreamingDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableKinesisStreamingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts table data replication to the specified Kinesis data stream at a timestamp chosen during the enable workflow. If this operation doesn't return results immediately, use DescribeKinesisStreamingDestination to check if streaming to the Kinesis data stream is ACTIVE.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams_kinesis.with_raw_response.enable_kinesis_streaming_destination(
    XAmzTargetEnableKinesisStreamingDestination.DYNAMO_DB_20120810_ENABLE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableKinesisStreamingDestinationErrorBody
```

**Async**

```python
result = await async_client.streams_kinesis.with_raw_response.enable_kinesis_streaming_destination(
    XAmzTargetEnableKinesisStreamingDestination.DYNAMO_DB_20120810_ENABLE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableKinesisStreamingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableKinesisStreamingDestinationOrStr](amazon_dynamodb/models/enums/x_amz_target_enable_kinesis_streaming_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [EnableKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/enable_kinesis_streaming_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/enable_kinesis_streaming_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_kinesis_streaming_destination(x_amz_target: XAmzTargetUpdateKinesisStreamingDestinationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateKinesisStreamingDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The command to update the Kinesis stream destination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams_kinesis.with_raw_response.update_kinesis_streaming_destination(
    XAmzTargetUpdateKinesisStreamingDestination.DYNAMO_DB_20120810_UPDATE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKinesisStreamingDestinationErrorBody
```

**Async**

```python
result = await async_client.streams_kinesis.with_raw_response.update_kinesis_streaming_destination(
    XAmzTargetUpdateKinesisStreamingDestination.DYNAMO_DB_20120810_UPDATE_KINESIS_STREAMING_DESTINATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKinesisStreamingDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateKinesisStreamingDestinationOrStr](amazon_dynamodb/models/enums/x_amz_target_update_kinesis_streaming_destination.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/update_kinesis_streaming_destination_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateKinesisStreamingDestinationErrorBody](amazon_dynamodb/errors/update_kinesis_streaming_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SubnetGroupApi

> Source: [SubnetGroupApi](amazon_dynamodb/apis/subnet_group_api.py)

<details>
<summary><code>def create_subnet_group(x_amz_target: XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new subnet group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subnet_group_api.with_raw_response.create_subnet_group(
    XAmzTargetAmazonDynamoDbSubnetGroupApi.AMAZON_DAXV3_CREATE_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.subnet_group_api.with_raw_response.create_subnet_group(
    XAmzTargetAmazonDynamoDbSubnetGroupApi.AMAZON_DAXV3_CREATE_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbSubnetGroupApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_subnet_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [CreateSubnetGroupErrorBody](amazon_dynamodb/errors/create_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSubnetGroupErrorBody](amazon_dynamodb/errors/create_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_subnet_group(x_amz_target: XAmzTargetDeleteSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a subnet group. You cannot delete a subnet group if it is associated with any DAX clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subnet_group_api.with_raw_response.delete_subnet_group(
    XAmzTargetDeleteSubnetGroup.AMAZON_DAXV3_DELETE_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.subnet_group_api.with_raw_response.delete_subnet_group(
    XAmzTargetDeleteSubnetGroup.AMAZON_DAXV3_DELETE_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSubnetGroupOrStr](amazon_dynamodb/models/enums/x_amz_target_delete_subnet_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DeleteSubnetGroupErrorBody](amazon_dynamodb/errors/delete_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSubnetGroupErrorBody](amazon_dynamodb/errors/delete_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_subnet_groups(x_amz_target: XAmzTargetDescribeSubnetGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSubnetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of subnet group descriptions. If a subnet group name is specified, the list will contain only the description of that group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subnet_group_api.with_raw_response.describe_subnet_groups(
    XAmzTargetDescribeSubnetGroups.AMAZON_DAXV3_DESCRIBE_SUBNET_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSubnetGroupsErrorBody
```

**Async**

```python
result = await async_client.subnet_group_api.with_raw_response.describe_subnet_groups(
    XAmzTargetDescribeSubnetGroups.AMAZON_DAXV3_DESCRIBE_SUBNET_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSubnetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSubnetGroupsOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_subnet_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeSubnetGroupsErrorBody](amazon_dynamodb/errors/describe_subnet_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSubnetGroupsErrorBody](amazon_dynamodb/errors/describe_subnet_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subnet_group(x_amz_target: XAmzTargetUpdateSubnetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing subnet group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subnet_group_api.with_raw_response.update_subnet_group(
    XAmzTargetUpdateSubnetGroup.AMAZON_DAXV3_UPDATE_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.subnet_group_api.with_raw_response.update_subnet_group(
    XAmzTargetUpdateSubnetGroup.AMAZON_DAXV3_UPDATE_SUBNET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSubnetGroupOrStr](amazon_dynamodb/models/enums/x_amz_target_update_subnet_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateSubnetGroupErrorBody](amazon_dynamodb/errors/update_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSubnetGroupErrorBody](amazon_dynamodb/errors/update_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tables

> Source: [Tables](amazon_dynamodb/apis/tables.py)

<details>
<summary><code>def create_table(x_amz_target: XAmzTargetAmazonDynamoDbTablesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The CreateTable operation adds a new table to your account. In an Amazon Web Services account, table names must be unique within each Region. That is, you can have two tables with same name if you create the tables in different Regions. CreateTable is an asynchronous operation. Upon receiving a CreateTable request, DynamoDB immediately returns a response with a TableStatus of CREATING. After the table is created, DynamoDB sets the TableStatus to ACTIVE. You can perform read and write operations only on an ACTIVE table. You can optionally define secondary indexes on the new table, as part of the CreateTable operation. If you want to create multiple tables with secondary indexes on them, you must create the tables sequentially. Only one table with secondary indexes can be in the CREATING state at any given time. You can use the DescribeTable action to check the table status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.create_table(XAmzTargetAmazonDynamoDbTablesApi.DYNAMO_DB_20120810_CREATE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.create_table(
    XAmzTargetAmazonDynamoDbTablesApi.DYNAMO_DB_20120810_CREATE_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbTablesApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_tables_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [CreateTableErrorBody](amazon_dynamodb/errors/create_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTableErrorBody](amazon_dynamodb/errors/create_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_table(x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The DeleteTable operation deletes a table and all of its items. After a DeleteTable request, the specified table is in the DELETING state until DynamoDB completes the deletion. If the table is in the ACTIVE state, you can delete it. If a table is in CREATING or UPDATING states, then DynamoDB returns a ResourceInUseException. If the specified table does not exist, DynamoDB returns a ResourceNotFoundException. If table is already in the DELETING state, no error is returned. DynamoDB might continue to accept data read and write operations, such as GetItem and PutItem, on a table in the DELETING state until the table deletion is complete. For the full list of table states, see TableStatus. When you delete a table, any indexes on that table are also deleted. If you have DynamoDB Streams enabled on the table, then the corresponding stream on that table goes into the DISABLED state, and the stream is automatically deleted after 24 hours. Use the DescribeTable action to check the status of the table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.delete_table(XAmzTargetDeleteTable.DYNAMO_DB_20120810_DELETE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.delete_table(XAmzTargetDeleteTable.DYNAMO_DB_20120810_DELETE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTableOrStr](amazon_dynamodb/models/enums/x_amz_target_delete_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DeleteTableErrorBody](amazon_dynamodb/errors/delete_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTableErrorBody](amazon_dynamodb/errors/delete_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_endpoints(x_amz_target: XAmzTargetDescribeEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the regional endpoint information. For more information on policy permissions, please see Internetwork traffic privacy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.describe_endpoints(
    XAmzTargetDescribeEndpoints.DYNAMO_DB_20120810_DESCRIBE_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.tables.with_raw_response.describe_endpoints(
    XAmzTargetDescribeEndpoints.DYNAMO_DB_20120810_DESCRIBE_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEndpointsOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_endpoints.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [RawError](amazon_dynamodb/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_dynamodb/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_limits(x_amz_target: XAmzTargetDescribeLimitsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLimitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current provisioned-capacity quotas for your Amazon Web Services account in a Region, both for the Region as a whole and for any one DynamoDB table that you create there. When you establish an Amazon Web Services account, the account has initial quotas on the maximum read capacity units and write capacity units that you can provision across all of your DynamoDB tables in a given Region. Also, there are per-table quotas that apply when you create a table there. For more information, see Service, Account, and Table Quotas page in the Amazon DynamoDB Developer Guide. Although you can increase these quotas by filing a case at Amazon Web Services Support Center, obtaining the increase is not instantaneous. The DescribeLimits action lets you write code to compare the capacity you are currently using to those quotas imposed by your account so that you have enough time to apply for an increase before you hit a quota. For example, you could use one of the Amazon Web Services SDKs to do the following: Call DescribeLimits for a particular Region to obtain your current account quotas on provisioned capacity there. Create a variable to hold the aggregate read capacity units provisio

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.describe_limits(XAmzTargetDescribeLimits.DYNAMO_DB_20120810_DESCRIBE_LIMITS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLimitsErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.describe_limits(
    XAmzTargetDescribeLimits.DYNAMO_DB_20120810_DESCRIBE_LIMITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeLimitsOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_limits.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeLimitsErrorBody](amazon_dynamodb/errors/describe_limits_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLimitsErrorBody](amazon_dynamodb/errors/describe_limits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_table(x_amz_target: XAmzTargetDescribeTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the table, including the current status of the table, when it was created, the primary key schema, and any indexes on the table. If you issue a DescribeTable request immediately after a CreateTable request, DynamoDB might return a ResourceNotFoundException. This is because DescribeTable uses an eventually consistent query, and the metadata for your table might not be available at that moment. Wait for a few seconds, and then try the DescribeTable request again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.describe_table(XAmzTargetDescribeTable.DYNAMO_DB_20120810_DESCRIBE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.describe_table(
    XAmzTargetDescribeTable.DYNAMO_DB_20120810_DESCRIBE_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTableOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeTableErrorBody](amazon_dynamodb/errors/describe_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTableErrorBody](amazon_dynamodb/errors/describe_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_table_replica_auto_scaling(x_amz_target: XAmzTargetDescribeTableReplicaAutoScalingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTableReplicaAutoScalingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes auto scaling settings across replicas of the global table at once.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.describe_table_replica_auto_scaling(
    XAmzTargetDescribeTableReplicaAutoScaling.DYNAMO_DB_20120810_DESCRIBE_TABLE_REPLICA_AUTO_SCALING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTableReplicaAutoScalingErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.describe_table_replica_auto_scaling(
    XAmzTargetDescribeTableReplicaAutoScaling.DYNAMO_DB_20120810_DESCRIBE_TABLE_REPLICA_AUTO_SCALING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTableReplicaAutoScalingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTableReplicaAutoScalingOrStr](amazon_dynamodb/models/enums/x_amz_target_describe_table_replica_auto_scaling.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeTableReplicaAutoScalingErrorBody](amazon_dynamodb/errors/describe_table_replica_auto_scaling_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTableReplicaAutoScalingErrorBody](amazon_dynamodb/errors/describe_table_replica_auto_scaling_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_table_to_point_in_time2(x_amz_target: XAmzTargetExportTableToPointInTimeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExportTableToPointInTime2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports table data to an S3 bucket. The table must have point in time recovery enabled, and you can export data from any time within the point in time recovery window.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.export_table_to_point_in_time2(
    XAmzTargetExportTableToPointInTime.DYNAMO_DB_20120810_EXPORT_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportTableToPointInTime2ErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.export_table_to_point_in_time2(
    XAmzTargetExportTableToPointInTime.DYNAMO_DB_20120810_EXPORT_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportTableToPointInTime2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExportTableToPointInTimeOrStr](amazon_dynamodb/models/enums/x_amz_target_export_table_to_point_in_time.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ExportTableToPointInTime2ErrorBody](amazon_dynamodb/errors/export_table_to_point_in_time2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExportTableToPointInTime2ErrorBody](amazon_dynamodb/errors/export_table_to_point_in_time2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_table2(x_amz_target: XAmzTargetImportTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportTable2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports table data from an S3 bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.import_table2(XAmzTargetImportTable.DYNAMO_DB_20120810_IMPORT_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportTable2ErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.import_table2(
    XAmzTargetImportTable.DYNAMO_DB_20120810_IMPORT_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportTable2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportTableOrStr](amazon_dynamodb/models/enums/x_amz_target_import_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ImportTable2ErrorBody](amazon_dynamodb/errors/import_table2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportTable2ErrorBody](amazon_dynamodb/errors/import_table2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tables(x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns an array of table names associated with the current account and endpoint. The output from ListTables is paginated, with each page returning a maximum of 100 table names.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.list_tables(XAmzTargetListTables.DYNAMO_DB_20120810_LIST_TABLES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTablesErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.list_tables(XAmzTargetListTables.DYNAMO_DB_20120810_LIST_TABLES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTablesOrStr](amazon_dynamodb/models/enums/x_amz_target_list_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListTablesErrorBody](amazon_dynamodb/errors/list_tables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTablesErrorBody](amazon_dynamodb/errors/list_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_table_from_backup2(x_amz_target: XAmzTargetRestoreTableFromBackupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreTableFromBackup2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new table from an existing backup. Any number of users can execute up to 50 concurrent restores (any type of restore) in a given account. You can call RestoreTableFromBackup at a maximum rate of 10 times per second. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.restore_table_from_backup2(
    XAmzTargetRestoreTableFromBackup.DYNAMO_DB_20120810_RESTORE_TABLE_FROM_BACKUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableFromBackup2ErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.restore_table_from_backup2(
    XAmzTargetRestoreTableFromBackup.DYNAMO_DB_20120810_RESTORE_TABLE_FROM_BACKUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableFromBackup2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreTableFromBackupOrStr](amazon_dynamodb/models/enums/x_amz_target_restore_table_from_backup.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [RestoreTableFromBackup2ErrorBody](amazon_dynamodb/errors/restore_table_from_backup2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreTableFromBackup2ErrorBody](amazon_dynamodb/errors/restore_table_from_backup2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_table_to_point_in_time2(x_amz_target: XAmzTargetRestoreTableToPointInTimeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreTableToPointInTime2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores the specified table to the specified point in time within EarliestRestorableDateTime and LatestRestorableDateTime. You can restore your table to any point in time in the last 35 days. You can set the recovery period to any value between 1 and 35 days. Any number of users can execute up to 50 concurrent restores (any type of restore) in a given account. When you restore using point in time recovery, DynamoDB restores your table data to the state based on the selected date and time (day:hour:minute:second) to a new table. Along with data, the following are also included on the new restored table using point in time recovery: Global secondary indexes (GSIs) Local secondary indexes (LSIs) Provisioned read and write capacity Encryption settings All these settings come from the current settings of the source table at the time of restore. You must manually set up the following on the restored table: Auto scaling policies IAM policies Amazon CloudWatch metrics and alarms Tags Stream settings Time to Live (TTL) settings Point in time recovery settings

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.restore_table_to_point_in_time2(
    XAmzTargetRestoreTableToPointInTime.DYNAMO_DB_20120810_RESTORE_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableToPointInTime2ErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.restore_table_to_point_in_time2(
    XAmzTargetRestoreTableToPointInTime.DYNAMO_DB_20120810_RESTORE_TABLE_TO_POINT_IN_TIME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableToPointInTime2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreTableToPointInTimeOrStr](amazon_dynamodb/models/enums/x_amz_target_restore_table_to_point_in_time.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [RestoreTableToPointInTime2ErrorBody](amazon_dynamodb/errors/restore_table_to_point_in_time2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreTableToPointInTime2ErrorBody](amazon_dynamodb/errors/restore_table_to_point_in_time2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_table(x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the provisioned throughput settings, global secondary indexes, DynamoDB Streams settings, or global table replica settings for a given table. You can only perform one of the following operations at once: Modify the provisioned throughput settings of the table. Remove a global secondary index from the table. Create a new global secondary index on the table. After the index begins backfilling, you can use UpdateTable to perform other operations. Enable or disable disassociation protection for the local global table replica. Disassociate the local global table replica and keep it as a standalone regional table. The Disassociate action must be the only replica update in the request. If the request includes any other update, UpdateTable fails with a ValidationException and the disassociation does not start. UpdateTable is an asynchronous operation; while it's executing, the table status changes from ACTIVE to UPDATING. While it's UPDATING, you can't issue another UpdateTable request. Use DescribeTable to monitor the table's status. To use this operation to disassociate a local replica, you must have the dynamodb:UpdateTable and dynamodb:DisassociateTableReplica IAM permissions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.update_table(XAmzTargetUpdateTable.DYNAMO_DB_20120810_UPDATE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.update_table(XAmzTargetUpdateTable.DYNAMO_DB_20120810_UPDATE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTableOrStr](amazon_dynamodb/models/enums/x_amz_target_update_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateTableErrorBody](amazon_dynamodb/errors/update_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTableErrorBody](amazon_dynamodb/errors/update_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_table_replica_auto_scaling(x_amz_target: XAmzTargetUpdateTableReplicaAutoScalingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTableReplicaAutoScalingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates auto scaling settings on your global tables at once.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.update_table_replica_auto_scaling(
    XAmzTargetUpdateTableReplicaAutoScaling.DYNAMO_DB_20120810_UPDATE_TABLE_REPLICA_AUTO_SCALING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTableReplicaAutoScalingErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.update_table_replica_auto_scaling(
    XAmzTargetUpdateTableReplicaAutoScaling.DYNAMO_DB_20120810_UPDATE_TABLE_REPLICA_AUTO_SCALING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTableReplicaAutoScalingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTableReplicaAutoScalingOrStr](amazon_dynamodb/models/enums/x_amz_target_update_table_replica_auto_scaling.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateTableReplicaAutoScalingErrorBody](amazon_dynamodb/errors/update_table_replica_auto_scaling_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTableReplicaAutoScalingErrorBody](amazon_dynamodb/errors/update_table_replica_auto_scaling_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_dynamodb/apis/tags.py)

<details>
<summary><code>def list_tags(x_amz_target: XAmzTargetAmazonDynamoDbTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all of the tags for a DAX cluster. You can call ListTags up to 10 times per second, per account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags(XAmzTargetAmazonDynamoDbTagsApi.AMAZON_DAXV3_LIST_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags(XAmzTargetAmazonDynamoDbTagsApi.AMAZON_DAXV3_LIST_TAGS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbTagsApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListTagsErrorBody](amazon_dynamodb/errors/list_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsErrorBody](amazon_dynamodb/errors/list_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_of_resource(x_amz_target: XAmzTargetListTagsOfResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsOfResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all tags on an Amazon DynamoDB resource. You can call ListTagsOfResource up to 10 times per second, per account. For an overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_of_resource(
    XAmzTargetListTagsOfResource.DYNAMO_DB_20120810_LIST_TAGS_OF_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsOfResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_of_resource(
    XAmzTargetListTagsOfResource.DYNAMO_DB_20120810_LIST_TAGS_OF_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsOfResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsOfResourceOrStr](amazon_dynamodb/models/enums/x_amz_target_list_tags_of_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ListTagsOfResourceErrorBody](amazon_dynamodb/errors/list_tags_of_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsOfResourceErrorBody](amazon_dynamodb/errors/list_tags_of_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associate a set of tags with an Amazon DynamoDB resource. You can then activate these user-defined tags so that they appear on the Billing and Cost Management console for cost allocation tracking. You can call TagResource up to five times per second, per account. TagResource is an asynchronous operation. If you issue a ListTagsOfResource request immediately after a TagResource request, DynamoDB might return your previous tag set, if there was one, or an empty tag set. This is because ListTagsOfResource uses an eventually consistent query, and the metadata for your tags or table might not be available at that moment. Wait for a few seconds, and then try the ListTagsOfResource request again. The application or removal of tags using TagResource and UntagResource APIs is eventually consistent. ListTagsOfResource API will only reflect the changes after a few seconds. For an overview on tagging DynamoDB resources, see Tagging for DynamoDB in the Amazon DynamoDB Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource(XAmzTargetTagResource.DYNAMO_DB_20120810_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource(XAmzTargetTagResource.DYNAMO_DB_20120810_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_dynamodb/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [TagResourceErrorBody](amazon_dynamodb/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_dynamodb/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Transactions

> Source: [Transactions](amazon_dynamodb/apis/transactions.py)

<details>
<summary><code>def execute_transaction2(x_amz_target: XAmzTargetExecuteTransactionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteTransaction2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation allows you to perform transactional reads or writes on data stored in DynamoDB, using PartiQL. The entire transaction must consist of either read statements or write statements, you cannot mix both in one transaction. The EXISTS function is an exception and can be used to check the condition of specific attributes of the item in a similar manner to ConditionCheck in the TransactWriteItems API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transactions.with_raw_response.execute_transaction2(
    XAmzTargetExecuteTransaction.DYNAMO_DB_20120810_EXECUTE_TRANSACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteTransaction2ErrorBody
```

**Async**

```python
result = await async_client.transactions.with_raw_response.execute_transaction2(
    XAmzTargetExecuteTransaction.DYNAMO_DB_20120810_EXECUTE_TRANSACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteTransaction2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExecuteTransactionOrStr](amazon_dynamodb/models/enums/x_amz_target_execute_transaction.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [ExecuteTransaction2ErrorBody](amazon_dynamodb/errors/execute_transaction2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteTransaction2ErrorBody](amazon_dynamodb/errors/execute_transaction2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def transact_get_items2(x_amz_target: XAmzTargetTransactGetItemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TransactGetItems2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

TransactGetItems is a synchronous operation that atomically retrieves multiple items from one or more tables (but not from indexes) in a single account and Region. A TransactGetItems call can contain up to 100 TransactGetItem objects, each of which contains a Get structure that specifies an item to retrieve from a table in the account and Region. A call to TransactGetItems cannot retrieve items from tables in more than one Amazon Web Services account or Region. The aggregate size of the items in the transaction cannot exceed 4 MB. DynamoDB rejects the entire TransactGetItems request if any of the following is true: A conflicting operation is in the process of updating an item to be read. There is insufficient provisioned capacity for the transaction to be completed. There is a user error, such as an invalid data format. The aggregate size of the items in the transaction exceeded 4 MB.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transactions.with_raw_response.transact_get_items2(
    XAmzTargetTransactGetItems.DYNAMO_DB_20120810_TRANSACT_GET_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactGetItems2ErrorBody
```

**Async**

```python
result = await async_client.transactions.with_raw_response.transact_get_items2(
    XAmzTargetTransactGetItems.DYNAMO_DB_20120810_TRANSACT_GET_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactGetItems2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTransactGetItemsOrStr](amazon_dynamodb/models/enums/x_amz_target_transact_get_items.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [TransactGetItems2ErrorBody](amazon_dynamodb/errors/transact_get_items2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TransactGetItems2ErrorBody](amazon_dynamodb/errors/transact_get_items2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def transact_write_items2(x_amz_target: XAmzTargetTransactWriteItemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TransactWriteItems2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

TransactWriteItems is a synchronous write operation that groups up to 100 action requests. These actions can target items in different tables, but not in different Amazon Web Services accounts or Regions, and no two actions can target the same item. For example, you cannot both ConditionCheck and Update the same item. The aggregate size of the items in the transaction cannot exceed 4 MB. The actions are completed atomically so that either all of them succeed, or all of them fail. They are defined by the following objects: Put — Initiates a PutItem operation to write a new item. This structure specifies the primary key of the item to be written, the name of the table to write it in, an optional condition expression that must be satisfied for the write to succeed, a list of the item's attributes, and a field indicating whether to retrieve the item's attributes if the condition is not met. Update — Initiates an UpdateItem operation to update an existing item. This structure specifies the primary key of the item to be updated, the name of the table where it resides, an optional condition expression that must be satisfied for the update to succeed, an expression that defines one or more

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transactions.with_raw_response.transact_write_items2(
    XAmzTargetTransactWriteItems.DYNAMO_DB_20120810_TRANSACT_WRITE_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactWriteItems2ErrorBody
```

**Async**

```python
result = await async_client.transactions.with_raw_response.transact_write_items2(
    XAmzTargetTransactWriteItems.DYNAMO_DB_20120810_TRANSACT_WRITE_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransactWriteItems2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTransactWriteItemsOrStr](amazon_dynamodb/models/enums/x_amz_target_transact_write_items.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [TransactWriteItems2ErrorBody](amazon_dynamodb/errors/transact_write_items2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TransactWriteItems2ErrorBody](amazon_dynamodb/errors/transact_write_items2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ttl

> Source: [Ttl](amazon_dynamodb/apis/ttl.py)

<details>
<summary><code>def describe_time_to_live(x_amz_target: XAmzTargetAmazonDynamoDbTtlApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTimeToLiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gives a description of the Time to Live (TTL) status on the specified table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ttl.with_raw_response.describe_time_to_live(
    XAmzTargetAmazonDynamoDbTtlApi.DYNAMO_DB_20120810_DESCRIBE_TIME_TO_LIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTimeToLiveErrorBody
```

**Async**

```python
result = await async_client.ttl.with_raw_response.describe_time_to_live(
    XAmzTargetAmazonDynamoDbTtlApi.DYNAMO_DB_20120810_DESCRIBE_TIME_TO_LIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTimeToLiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonDynamoDbTtlApiOrStr](amazon_dynamodb/models/enums/x_amz_target_amazon_dynamo_db_ttl_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [DescribeTimeToLiveErrorBody](amazon_dynamodb/errors/describe_time_to_live_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTimeToLiveErrorBody](amazon_dynamodb/errors/describe_time_to_live_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_time_to_live(x_amz_target: XAmzTargetUpdateTimeToLiveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTimeToLiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The UpdateTimeToLive method enables or disables Time to Live (TTL) for the specified table. A successful UpdateTimeToLive call returns the current TimeToLiveSpecification. It can take up to one hour for the change to fully process. Any additional UpdateTimeToLive calls for the same table during this one hour duration result in a ValidationException. TTL compares the current time in epoch time format to the time stored in the TTL attribute of an item. If the epoch time value stored in the attribute is less than the current time, the item is marked as expired and subsequently deleted. The epoch time format is the number of seconds elapsed since 12:00:00 AM January 1, 1970 UTC. DynamoDB deletes expired items on a best-effort basis to ensure availability of throughput for other data operations. DynamoDB typically deletes expired items within two days of expiration. The exact duration within which an item gets deleted after expiration is specific to the nature of the workload. Items that have expired and not been deleted will still show up in reads, queries, and scans. As items are deleted, they are removed from any local secondary index and global secondary index immediately in the sam

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ttl.with_raw_response.update_time_to_live(
    XAmzTargetUpdateTimeToLive.DYNAMO_DB_20120810_UPDATE_TIME_TO_LIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTimeToLiveErrorBody
```

**Async**

```python
result = await async_client.ttl.with_raw_response.update_time_to_live(
    XAmzTargetUpdateTimeToLive.DYNAMO_DB_20120810_UPDATE_TIME_TO_LIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTimeToLiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTimeToLiveOrStr](amazon_dynamodb/models/enums/x_amz_target_update_time_to_live.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_dynamodb/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_dynamodb/core/results.py)&#91;None, [UpdateTimeToLiveErrorBody](amazon_dynamodb/errors/update_time_to_live_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTimeToLiveErrorBody](amazon_dynamodb/errors/update_time_to_live_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 421, 500 | <code>[RawError](amazon_dynamodb/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_dynamodb/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

