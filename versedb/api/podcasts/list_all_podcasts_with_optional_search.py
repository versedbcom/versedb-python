from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_all_podcasts_with_optional_search_response_200 import ListAllPodcastsWithOptionalSearchResponse200
from ...models.list_all_podcasts_with_optional_search_response_403 import ListAllPodcastsWithOptionalSearchResponse403
from ...models.too_many_requests_error import TooManyRequestsError
from ...models.unauthorized_error import UnauthorizedError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    language: str | Unset = UNSET,
    category: list[str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    params["type"] = type_

    params["language"] = language

    json_category: list[str] | Unset = UNSET
    if not isinstance(category, Unset):
        json_category = category

    params["category"] = json_category

    params["sort"] = sort

    params["limit"] = limit

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/podcasts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ListAllPodcastsWithOptionalSearchResponse200
    | ListAllPodcastsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    if response.status_code == 200:
        response_200 = ListAllPodcastsWithOptionalSearchResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = UnauthorizedError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListAllPodcastsWithOptionalSearchResponse403.from_dict(response.json())

        return response_403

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
    ListAllPodcastsWithOptionalSearchResponse200
    | ListAllPodcastsWithOptionalSearchResponse403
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
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    language: str | Unset = UNSET,
    category: list[str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[
    ListAllPodcastsWithOptionalSearchResponse200
    | ListAllPodcastsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
]:
    """List all podcasts with optional search

     Returns a paginated list of comics and manga podcasts and YouTube channels, plus
    the languages and categories present in the catalog. Filter with `q`, `type`,
    `language`, or `category`, and order with `sort`.

    Args:
        q (str | Unset): Search by podcast name.
        type_ (str | Unset): Filter by type (podcast or youtube). Separate several with commas
            (podcast,youtube) to match any of them.
        language (str | Unset): Filter by language code (e.g., en, ja, fr). Separate several with
            commas (en,ja) to match any of them.
        category (list[str] | Unset): Filter by category name; a podcast matching any of them is
            returned.
        sort (str | Unset): Order: name (default), latest_episodes, newest, popular (most
            followers) or updated (recently synced).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAllPodcastsWithOptionalSearchResponse200 | ListAllPodcastsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        q=q,
        type_=type_,
        language=language,
        category=category,
        sort=sort,
        limit=limit,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    language: str | Unset = UNSET,
    category: list[str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> (
    ListAllPodcastsWithOptionalSearchResponse200
    | ListAllPodcastsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """List all podcasts with optional search

     Returns a paginated list of comics and manga podcasts and YouTube channels, plus
    the languages and categories present in the catalog. Filter with `q`, `type`,
    `language`, or `category`, and order with `sort`.

    Args:
        q (str | Unset): Search by podcast name.
        type_ (str | Unset): Filter by type (podcast or youtube). Separate several with commas
            (podcast,youtube) to match any of them.
        language (str | Unset): Filter by language code (e.g., en, ja, fr). Separate several with
            commas (en,ja) to match any of them.
        category (list[str] | Unset): Filter by category name; a podcast matching any of them is
            returned.
        sort (str | Unset): Order: name (default), latest_episodes, newest, popular (most
            followers) or updated (recently synced).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAllPodcastsWithOptionalSearchResponse200 | ListAllPodcastsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError
    """

    return sync_detailed(
        client=client,
        q=q,
        type_=type_,
        language=language,
        category=category,
        sort=sort,
        limit=limit,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    language: str | Unset = UNSET,
    category: list[str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[
    ListAllPodcastsWithOptionalSearchResponse200
    | ListAllPodcastsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
]:
    """List all podcasts with optional search

     Returns a paginated list of comics and manga podcasts and YouTube channels, plus
    the languages and categories present in the catalog. Filter with `q`, `type`,
    `language`, or `category`, and order with `sort`.

    Args:
        q (str | Unset): Search by podcast name.
        type_ (str | Unset): Filter by type (podcast or youtube). Separate several with commas
            (podcast,youtube) to match any of them.
        language (str | Unset): Filter by language code (e.g., en, ja, fr). Separate several with
            commas (en,ja) to match any of them.
        category (list[str] | Unset): Filter by category name; a podcast matching any of them is
            returned.
        sort (str | Unset): Order: name (default), latest_episodes, newest, popular (most
            followers) or updated (recently synced).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAllPodcastsWithOptionalSearchResponse200 | ListAllPodcastsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        q=q,
        type_=type_,
        language=language,
        category=category,
        sort=sort,
        limit=limit,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    language: str | Unset = UNSET,
    category: list[str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> (
    ListAllPodcastsWithOptionalSearchResponse200
    | ListAllPodcastsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """List all podcasts with optional search

     Returns a paginated list of comics and manga podcasts and YouTube channels, plus
    the languages and categories present in the catalog. Filter with `q`, `type`,
    `language`, or `category`, and order with `sort`.

    Args:
        q (str | Unset): Search by podcast name.
        type_ (str | Unset): Filter by type (podcast or youtube). Separate several with commas
            (podcast,youtube) to match any of them.
        language (str | Unset): Filter by language code (e.g., en, ja, fr). Separate several with
            commas (en,ja) to match any of them.
        category (list[str] | Unset): Filter by category name; a podcast matching any of them is
            returned.
        sort (str | Unset): Order: name (default), latest_episodes, newest, popular (most
            followers) or updated (recently synced).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAllPodcastsWithOptionalSearchResponse200 | ListAllPodcastsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError
    """

    return (
        await asyncio_detailed(
            client=client,
            q=q,
            type_=type_,
            language=language,
            category=category,
            sort=sort,
            limit=limit,
            page=page,
        )
    ).parsed
