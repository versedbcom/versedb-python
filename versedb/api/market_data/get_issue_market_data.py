from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_issue_market_data_response_200 import GetIssueMarketDataResponse200
from ...models.get_issue_market_data_response_403 import GetIssueMarketDataResponse403
from ...models.get_issue_market_data_response_404 import GetIssueMarketDataResponse404
from ...models.too_many_requests_error import TooManyRequestsError
from ...models.unauthorized_error import UnauthorizedError
from ...types import Response


def _get_kwargs(
    issue_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/issues/{issue_id}/market".format(
            issue_id=quote(str(issue_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    GetIssueMarketDataResponse200
    | GetIssueMarketDataResponse403
    | GetIssueMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    if response.status_code == 200:
        response_200 = GetIssueMarketDataResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = UnauthorizedError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetIssueMarketDataResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetIssueMarketDataResponse404.from_dict(response.json())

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
    GetIssueMarketDataResponse200
    | GetIssueMarketDataResponse403
    | GetIssueMarketDataResponse404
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
    issue_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    GetIssueMarketDataResponse200
    | GetIssueMarketDataResponse403
    | GetIssueMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
]:
    """Get an issue's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns the aggregate market figures the issue page's Market tab shows: the estimated value range
    with its trend and the sales behind it, prices by grade for the standard edition, the sale figures
    of each variant, the grading companies' census and the last year of price snapshots. Only
    aggregates: no individual sale or marketplace listing is returned. Amounts are in USD, rounded to
    the cent. A figure nothing prices is null, and a part with nothing in it is an empty list. An issue
    without market data returns `market_enabled: false` with `estimate` null and every list empty.

    Args:
        issue_id (int): The issue ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetIssueMarketDataResponse200 | GetIssueMarketDataResponse403 | GetIssueMarketDataResponse404 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        issue_id=issue_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    issue_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> (
    GetIssueMarketDataResponse200
    | GetIssueMarketDataResponse403
    | GetIssueMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """Get an issue's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns the aggregate market figures the issue page's Market tab shows: the estimated value range
    with its trend and the sales behind it, prices by grade for the standard edition, the sale figures
    of each variant, the grading companies' census and the last year of price snapshots. Only
    aggregates: no individual sale or marketplace listing is returned. Amounts are in USD, rounded to
    the cent. A figure nothing prices is null, and a part with nothing in it is an empty list. An issue
    without market data returns `market_enabled: false` with `estimate` null and every list empty.

    Args:
        issue_id (int): The issue ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetIssueMarketDataResponse200 | GetIssueMarketDataResponse403 | GetIssueMarketDataResponse404 | TooManyRequestsError | UnauthorizedError
    """

    return sync_detailed(
        issue_id=issue_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    issue_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    GetIssueMarketDataResponse200
    | GetIssueMarketDataResponse403
    | GetIssueMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
]:
    """Get an issue's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns the aggregate market figures the issue page's Market tab shows: the estimated value range
    with its trend and the sales behind it, prices by grade for the standard edition, the sale figures
    of each variant, the grading companies' census and the last year of price snapshots. Only
    aggregates: no individual sale or marketplace listing is returned. Amounts are in USD, rounded to
    the cent. A figure nothing prices is null, and a part with nothing in it is an empty list. An issue
    without market data returns `market_enabled: false` with `estimate` null and every list empty.

    Args:
        issue_id (int): The issue ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetIssueMarketDataResponse200 | GetIssueMarketDataResponse403 | GetIssueMarketDataResponse404 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        issue_id=issue_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    issue_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> (
    GetIssueMarketDataResponse200
    | GetIssueMarketDataResponse403
    | GetIssueMarketDataResponse404
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """Get an issue's market data.

     Available only to VerseDB Developers plans ([see plans](https://developers.versedb.com/#plans)).

    Returns the aggregate market figures the issue page's Market tab shows: the estimated value range
    with its trend and the sales behind it, prices by grade for the standard edition, the sale figures
    of each variant, the grading companies' census and the last year of price snapshots. Only
    aggregates: no individual sale or marketplace listing is returned. Amounts are in USD, rounded to
    the cent. A figure nothing prices is null, and a part with nothing in it is an empty list. An issue
    without market data returns `market_enabled: false` with `estimate` null and every list empty.

    Args:
        issue_id (int): The issue ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetIssueMarketDataResponse200 | GetIssueMarketDataResponse403 | GetIssueMarketDataResponse404 | TooManyRequestsError | UnauthorizedError
    """

    return (
        await asyncio_detailed(
            issue_id=issue_id,
            client=client,
        )
    ).parsed
