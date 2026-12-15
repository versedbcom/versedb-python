from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_all_teams_with_optional_search_response_200 import ListAllTeamsWithOptionalSearchResponse200
from ...models.list_all_teams_with_optional_search_response_403 import ListAllTeamsWithOptionalSearchResponse403
from ...models.too_many_requests_error import TooManyRequestsError
from ...models.unauthorized_error import UnauthorizedError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    character_ids: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    direction: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
    languages: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    params["character_ids"] = character_ids

    params["status"] = status

    params["sort"] = sort

    params["direction"] = direction

    params["limit"] = limit

    params["page"] = page

    params["languages"] = languages

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/teams",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ListAllTeamsWithOptionalSearchResponse200
    | ListAllTeamsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    if response.status_code == 200:
        response_200 = ListAllTeamsWithOptionalSearchResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = UnauthorizedError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ListAllTeamsWithOptionalSearchResponse403.from_dict(response.json())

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
    ListAllTeamsWithOptionalSearchResponse200
    | ListAllTeamsWithOptionalSearchResponse403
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
    character_ids: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    direction: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
    languages: str | Unset = UNSET,
) -> Response[
    ListAllTeamsWithOptionalSearchResponse200
    | ListAllTeamsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
]:
    """List all teams with optional search

     Returns a paginated list of teams. Use `q` to search by team name.

    Args:
        q (str | Unset): Search by team name.
        character_ids (str | Unset): Comma-separated character IDs. Returns a team every one of
            them has been a member of.
        status (str | Unset): Filter by status: active (never disbanded) or disbanded. Separate
            both with a comma (active,disbanded) to match either.
        sort (str | Unset): Sort field (name, formation_date, cached_characters_count,
            cached_issues_count). Passing sort replaces the relevance ordering applied to q results.
        direction (str | Unset): Sort direction (asc, desc).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.
        languages (str | Unset): Keep only these languages in the `_i18n` maps (comma-separated
            BCP 47 tags). No other field changes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAllTeamsWithOptionalSearchResponse200 | ListAllTeamsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        q=q,
        character_ids=character_ids,
        status=status,
        sort=sort,
        direction=direction,
        limit=limit,
        page=page,
        languages=languages,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    character_ids: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    direction: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
    languages: str | Unset = UNSET,
) -> (
    ListAllTeamsWithOptionalSearchResponse200
    | ListAllTeamsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """List all teams with optional search

     Returns a paginated list of teams. Use `q` to search by team name.

    Args:
        q (str | Unset): Search by team name.
        character_ids (str | Unset): Comma-separated character IDs. Returns a team every one of
            them has been a member of.
        status (str | Unset): Filter by status: active (never disbanded) or disbanded. Separate
            both with a comma (active,disbanded) to match either.
        sort (str | Unset): Sort field (name, formation_date, cached_characters_count,
            cached_issues_count). Passing sort replaces the relevance ordering applied to q results.
        direction (str | Unset): Sort direction (asc, desc).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.
        languages (str | Unset): Keep only these languages in the `_i18n` maps (comma-separated
            BCP 47 tags). No other field changes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAllTeamsWithOptionalSearchResponse200 | ListAllTeamsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError
    """

    return sync_detailed(
        client=client,
        q=q,
        character_ids=character_ids,
        status=status,
        sort=sort,
        direction=direction,
        limit=limit,
        page=page,
        languages=languages,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    character_ids: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    direction: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
    languages: str | Unset = UNSET,
) -> Response[
    ListAllTeamsWithOptionalSearchResponse200
    | ListAllTeamsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
]:
    """List all teams with optional search

     Returns a paginated list of teams. Use `q` to search by team name.

    Args:
        q (str | Unset): Search by team name.
        character_ids (str | Unset): Comma-separated character IDs. Returns a team every one of
            them has been a member of.
        status (str | Unset): Filter by status: active (never disbanded) or disbanded. Separate
            both with a comma (active,disbanded) to match either.
        sort (str | Unset): Sort field (name, formation_date, cached_characters_count,
            cached_issues_count). Passing sort replaces the relevance ordering applied to q results.
        direction (str | Unset): Sort direction (asc, desc).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.
        languages (str | Unset): Keep only these languages in the `_i18n` maps (comma-separated
            BCP 47 tags). No other field changes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListAllTeamsWithOptionalSearchResponse200 | ListAllTeamsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        q=q,
        character_ids=character_ids,
        status=status,
        sort=sort,
        direction=direction,
        limit=limit,
        page=page,
        languages=languages,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    q: str | Unset = UNSET,
    character_ids: str | Unset = UNSET,
    status: str | Unset = UNSET,
    sort: str | Unset = UNSET,
    direction: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
    languages: str | Unset = UNSET,
) -> (
    ListAllTeamsWithOptionalSearchResponse200
    | ListAllTeamsWithOptionalSearchResponse403
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """List all teams with optional search

     Returns a paginated list of teams. Use `q` to search by team name.

    Args:
        q (str | Unset): Search by team name.
        character_ids (str | Unset): Comma-separated character IDs. Returns a team every one of
            them has been a member of.
        status (str | Unset): Filter by status: active (never disbanded) or disbanded. Separate
            both with a comma (active,disbanded) to match either.
        sort (str | Unset): Sort field (name, formation_date, cached_characters_count,
            cached_issues_count). Passing sort replaces the relevance ordering applied to q results.
        direction (str | Unset): Sort direction (asc, desc).
        limit (int | Unset): Number of results per page (max 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.
        languages (str | Unset): Keep only these languages in the `_i18n` maps (comma-separated
            BCP 47 tags). No other field changes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListAllTeamsWithOptionalSearchResponse200 | ListAllTeamsWithOptionalSearchResponse403 | TooManyRequestsError | UnauthorizedError
    """

    return (
        await asyncio_detailed(
            client=client,
            q=q,
            character_ids=character_ids,
            status=status,
            sort=sort,
            direction=direction,
            limit=limit,
            page=page,
            languages=languages,
        )
    ).parsed
