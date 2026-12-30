from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_variant_market_data_response_200 import GetVariantMarketDataResponse200
from ...models.get_variant_market_data_response_403 import GetVariantMarketDataResponse403
from ...models.get_variant_market_data_response_404 import GetVariantMarketDataResponse404
from ...models.too_many_requests_error import TooManyRequestsError
from ...models.unauthorized_error import UnauthorizedError
from ...types import Response


def _get_kwargs(
    variant_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/variants/{variant_id}/market".format(
            variant_id=quote(str(variant_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    GetVariantMarketDataResponse200
    | GetVariantMarketDataResponse403
    | GetVariantMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    if response.status_code == 200:
        response_200 = GetVariantMarketDataResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = UnauthorizedError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetVariantMarketDataResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetVariantMarketDataResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = TooManyRequestsError.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    GetVariantMarketDataResponse200
    | GetVariantMarketDataResponse403
    | GetVariantMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    variant_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    GetVariantMarketDataResponse200
    | GetVariantMarketDataResponse403
    | GetVariantMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
]:
    """Get a variant's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns one variant's aggregate market figures: its sale figures and prices by grade for its own
    sales. Only aggregates: no individual sale or marketplace listing is returned. Amounts are in USD,
    rounded to the cent. `values` is null for a variant with no sales, and `prices_by_grade` is empty
    when nothing prices it. The estimated value, census and price history belong to the issue: read them
    from the issue's market data with `issue_id`. A variant whose issue has no market data returns
    `market_enabled: false`.

    Args:
        variant_id (int): The variant ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVariantMarketDataResponse200 | GetVariantMarketDataResponse403 | GetVariantMarketDataResponse404 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        variant_id=variant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    variant_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> (
    GetVariantMarketDataResponse200
    | GetVariantMarketDataResponse403
    | GetVariantMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """Get a variant's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns one variant's aggregate market figures: its sale figures and prices by grade for its own
    sales. Only aggregates: no individual sale or marketplace listing is returned. Amounts are in USD,
    rounded to the cent. `values` is null for a variant with no sales, and `prices_by_grade` is empty
    when nothing prices it. The estimated value, census and price history belong to the issue: read them
    from the issue's market data with `issue_id`. A variant whose issue has no market data returns
    `market_enabled: false`.

    Args:
        variant_id (int): The variant ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVariantMarketDataResponse200 | GetVariantMarketDataResponse403 | GetVariantMarketDataResponse404 | TooManyRequestsError | UnauthorizedError
    """

    return sync_detailed(
        variant_id=variant_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    variant_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    GetVariantMarketDataResponse200
    | GetVariantMarketDataResponse403
    | GetVariantMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
]:
    """Get a variant's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns one variant's aggregate market figures: its sale figures and prices by grade for its own
    sales. Only aggregates: no individual sale or marketplace listing is returned. Amounts are in USD,
    rounded to the cent. `values` is null for a variant with no sales, and `prices_by_grade` is empty
    when nothing prices it. The estimated value, census and price history belong to the issue: read them
    from the issue's market data with `issue_id`. A variant whose issue has no market data returns
    `market_enabled: false`.

    Args:
        variant_id (int): The variant ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVariantMarketDataResponse200 | GetVariantMarketDataResponse403 | GetVariantMarketDataResponse404 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        variant_id=variant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    variant_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> (
    GetVariantMarketDataResponse200
    | GetVariantMarketDataResponse403
    | GetVariantMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """Get a variant's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns one variant's aggregate market figures: its sale figures and prices by grade for its own
    sales. Only aggregates: no individual sale or marketplace listing is returned. Amounts are in USD,
    rounded to the cent. `values` is null for a variant with no sales, and `prices_by_grade` is empty
    when nothing prices it. The estimated value, census and price history belong to the issue: read them
    from the issue's market data with `issue_id`. A variant whose issue has no market data returns
    `market_enabled: false`.

    Args:
        variant_id (int): The variant ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVariantMarketDataResponse200 | GetVariantMarketDataResponse403 | GetVariantMarketDataResponse404 | TooManyRequestsError | UnauthorizedError
    """

    return (
        await asyncio_detailed(
            variant_id=variant_id,
            client=client,
        )
    ).parsed
