from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.backups import AsyncBackups
from .apis.batch import AsyncBatch
from .apis.bulk_operation import AsyncBulkOperation
from .apis.cluster_api import AsyncClusterApi
from .apis.contributor_insights import AsyncContributorInsights
from .apis.exports_imports import AsyncExportsImports
from .apis.global_tables import AsyncGlobalTables
from .apis.items import AsyncItems
from .apis.operations import AsyncOperations
from .apis.parameter_group_api import AsyncParameterGroupApi
from .apis.queries import AsyncQueries
from .apis.resource_policies import AsyncResourcePolicies
from .apis.streams_kinesis import AsyncStreamsKinesis
from .apis.subnet_group_api import AsyncSubnetGroupApi
from .apis.tables import AsyncTables
from .apis.tags import AsyncTags
from .apis.transactions import AsyncTransactions
from .apis.ttl import AsyncTtl
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDynamodbClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonDynamodbClient(BaseAmazonDynamodbClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonDynamodbClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_DYNAMODB_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def backups(self) -> AsyncBackups:
        return AsyncBackups(self._raw_client, self._server, self._auth)

    @cached_property
    def batch(self) -> AsyncBatch:
        return AsyncBatch(self._raw_client, self._server, self._auth)

    @cached_property
    def bulk_operation(self) -> AsyncBulkOperation:
        return AsyncBulkOperation(self._raw_client, self._server, self._auth)

    @cached_property
    def cluster_api(self) -> AsyncClusterApi:
        return AsyncClusterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def contributor_insights(self) -> AsyncContributorInsights:
        return AsyncContributorInsights(self._raw_client, self._server, self._auth)

    @cached_property
    def exports_imports(self) -> AsyncExportsImports:
        return AsyncExportsImports(self._raw_client, self._server, self._auth)

    @cached_property
    def global_tables(self) -> AsyncGlobalTables:
        return AsyncGlobalTables(self._raw_client, self._server, self._auth)

    @cached_property
    def items(self) -> AsyncItems:
        return AsyncItems(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def parameter_group_api(self) -> AsyncParameterGroupApi:
        return AsyncParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def queries(self) -> AsyncQueries:
        return AsyncQueries(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policies(self) -> AsyncResourcePolicies:
        return AsyncResourcePolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def streams_kinesis(self) -> AsyncStreamsKinesis:
        return AsyncStreamsKinesis(self._raw_client, self._server, self._auth)

    @cached_property
    def subnet_group_api(self) -> AsyncSubnetGroupApi:
        return AsyncSubnetGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tables(self) -> AsyncTables:
        return AsyncTables(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def transactions(self) -> AsyncTransactions:
        return AsyncTransactions(self._raw_client, self._server, self._auth)

    @cached_property
    def ttl(self) -> AsyncTtl:
        return AsyncTtl(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonDynamodbClient
