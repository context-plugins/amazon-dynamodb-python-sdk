from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.backups import Backups
from .apis.batch import Batch
from .apis.bulk_operation import BulkOperation
from .apis.cluster_api import ClusterApi
from .apis.contributor_insights import ContributorInsights
from .apis.exports_imports import ExportsImports
from .apis.global_tables import GlobalTables
from .apis.items import Items
from .apis.operations import Operations
from .apis.parameter_group_api import ParameterGroupApi
from .apis.queries import Queries
from .apis.resource_policies import ResourcePolicies
from .apis.streams_kinesis import StreamsKinesis
from .apis.subnet_group_api import SubnetGroupApi
from .apis.tables import Tables
from .apis.tags import Tags
from .apis.transactions import Transactions
from .apis.ttl import Ttl
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonDynamodbClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonDynamodbClient(BaseAmazonDynamodbClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def backups(self) -> Backups:
        return Backups(self._raw_client, self._server, self._auth)

    @cached_property
    def batch(self) -> Batch:
        return Batch(self._raw_client, self._server, self._auth)

    @cached_property
    def bulk_operation(self) -> BulkOperation:
        return BulkOperation(self._raw_client, self._server, self._auth)

    @cached_property
    def cluster_api(self) -> ClusterApi:
        return ClusterApi(self._raw_client, self._server, self._auth)

    @cached_property
    def contributor_insights(self) -> ContributorInsights:
        return ContributorInsights(self._raw_client, self._server, self._auth)

    @cached_property
    def exports_imports(self) -> ExportsImports:
        return ExportsImports(self._raw_client, self._server, self._auth)

    @cached_property
    def global_tables(self) -> GlobalTables:
        return GlobalTables(self._raw_client, self._server, self._auth)

    @cached_property
    def items(self) -> Items:
        return Items(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def parameter_group_api(self) -> ParameterGroupApi:
        return ParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def queries(self) -> Queries:
        return Queries(self._raw_client, self._server, self._auth)

    @cached_property
    def resource_policies(self) -> ResourcePolicies:
        return ResourcePolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def streams_kinesis(self) -> StreamsKinesis:
        return StreamsKinesis(self._raw_client, self._server, self._auth)

    @cached_property
    def subnet_group_api(self) -> SubnetGroupApi:
        return SubnetGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tables(self) -> Tables:
        return Tables(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def transactions(self) -> Transactions:
        return Transactions(self._raw_client, self._server, self._auth)

    @cached_property
    def ttl(self) -> Ttl:
        return Ttl(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonDynamodbClient
