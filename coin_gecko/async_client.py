from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.coins import AsyncCoins
from .apis.derivatives import AsyncDerivatives
from .apis.entities import AsyncEntities
from .apis.exchanges import AsyncExchanges
from .apis.global_api import AsyncGlobalApi
from .apis.misc import AsyncMisc
from .apis.nfts import AsyncNfts
from .apis.onchain import AsyncOnchain
from .apis.public_treasury_api import AsyncPublicTreasuryApi
from .apis.search_api import AsyncSearchApi
from .apis.simple import AsyncSimple
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseCoinGeckoClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncApiKeyQueryScheme,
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


class AsyncCoinGeckoClient(BaseCoinGeckoClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        header_auth: str | Callable[[], Awaitable[str]] | None = None,
        query_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "CoinGeckoClient/3.0.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "3.0.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if header_auth is None:
            header_auth = os.environ.get("COIN_GECKO_HEADER_AUTH", "").strip() or None
        if query_auth is None:
            query_auth = os.environ.get("COIN_GECKO_QUERY_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            header_auth=(
                AsyncApiKeyHeaderScheme("x-cg-demo-api-key", header_auth)
                if header_auth is not None
                else UnconfiguredAuthScheme("header_auth")
            ),
            query_auth=(
                AsyncApiKeyQueryScheme("x_cg_demo_api_key", query_auth)
                if query_auth is not None
                else UnconfiguredAuthScheme("query_auth")
            ),
        )

    @cached_property
    def coins(self) -> AsyncCoins:
        return AsyncCoins(self._raw_client, self._server, self._auth)

    @cached_property
    def derivatives(self) -> AsyncDerivatives:
        return AsyncDerivatives(self._raw_client, self._server, self._auth)

    @cached_property
    def entities(self) -> AsyncEntities:
        return AsyncEntities(self._raw_client, self._server, self._auth)

    @cached_property
    def exchanges(self) -> AsyncExchanges:
        return AsyncExchanges(self._raw_client, self._server, self._auth)

    @cached_property
    def global_api(self) -> AsyncGlobalApi:
        return AsyncGlobalApi(self._raw_client, self._server, self._auth)

    @cached_property
    def misc(self) -> AsyncMisc:
        return AsyncMisc(self._raw_client, self._server, self._auth)

    @cached_property
    def nfts(self) -> AsyncNfts:
        return AsyncNfts(self._raw_client, self._server, self._auth)

    @cached_property
    def onchain(self) -> AsyncOnchain:
        return AsyncOnchain(self._raw_client, self._server, self._auth)

    @cached_property
    def public_treasury_api(self) -> AsyncPublicTreasuryApi:
        return AsyncPublicTreasuryApi(self._raw_client, self._server, self._auth)

    @cached_property
    def search_api(self) -> AsyncSearchApi:
        return AsyncSearchApi(self._raw_client, self._server, self._auth)

    @cached_property
    def simple(self) -> AsyncSimple:
        return AsyncSimple(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncCoinGeckoClient
