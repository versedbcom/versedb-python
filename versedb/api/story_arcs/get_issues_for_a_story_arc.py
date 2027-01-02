from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_issues_for_a_story_arc_response_200 import GetIssuesForAStoryArcResponse200
from ...models.get_issues_for_a_story_arc_response_403 import GetIssuesForAStoryArcResponse403
from ...models.get_issues_for_a_story_arc_response_404 import GetIssuesForAStoryArcResponse404
from ...models.get_issues_for_a_story_arc_response_422 import GetIssuesForAStoryArcResponse422
from ...models.too_many_requests_error import TooManyRequestsError
from ...models.unauthorized_error import UnauthorizedError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    story_arc_id: int,
    *,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/story-arcs/{story_arc_id}/issues".format(
            story_arc_id=quote(str(story_arc_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    GetIssuesForAStoryArcResponse200
    | GetIssuesForAStoryArcResponse403
    | GetIssuesForAStoryArcResponse404
    | GetIssuesForAStoryArcResponse422
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    if response.status_code == 200:
        response_200 = GetIssuesForAStoryArcResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = UnauthorizedError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = GetIssuesForAStoryArcResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = GetIssuesForAStoryArcResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = GetIssuesForAStoryArcResponse422.from_dict(response.json())

        return response_422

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
    GetIssuesForAStoryArcResponse200
    | GetIssuesForAStoryArcResponse403
    | GetIssuesForAStoryArcResponse404
    | GetIssuesForAStoryArcResponse422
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
    story_arc_id: int,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[
    GetIssuesForAStoryArcResponse200
    | GetIssuesForAStoryArcResponse403
    | GetIssuesForAStoryArcResponse404
    | GetIssuesForAStoryArcResponse422
    | TooManyRequestsError
    | UnauthorizedError
]:
    """Get issues in story arc reading order

     Returns live issues in reading order. Ties in issue_order are sorted by release date, then issue ID.
    Missing positions and dates sort last. meta.ordered_count is the number of live issues with a stored
    position across all pages. It is zero for an unnumbered arc. meta.has_reading_order is true when the
    positions run from 1 through the total without gaps or duplicates. Requires read:public.

    Args:
        story_arc_id (int): The story arc ID.
        limit (int | Unset): Issues per page (default 20, maximum 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetIssuesForAStoryArcResponse200 | GetIssuesForAStoryArcResponse403 | GetIssuesForAStoryArcResponse404 | GetIssuesForAStoryArcResponse422 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        story_arc_id=story_arc_id,
        limit=limit,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    story_arc_id: int,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> (
    GetIssuesForAStoryArcResponse200
    | GetIssuesForAStoryArcResponse403
    | GetIssuesForAStoryArcResponse404
    | GetIssuesForAStoryArcResponse422
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """Get issues in story arc reading order

     Returns live issues in reading order. Ties in issue_order are sorted by release date, then issue ID.
    Missing positions and dates sort last. meta.ordered_count is the number of live issues with a stored
    position across all pages. It is zero for an unnumbered arc. meta.has_reading_order is true when the
    positions run from 1 through the total without gaps or duplicates. Requires read:public.

    Args:
        story_arc_id (int): The story arc ID.
        limit (int | Unset): Issues per page (default 20, maximum 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetIssuesForAStoryArcResponse200 | GetIssuesForAStoryArcResponse403 | GetIssuesForAStoryArcResponse404 | GetIssuesForAStoryArcResponse422 | TooManyRequestsError | UnauthorizedError
    """

    return sync_detailed(
        story_arc_id=story_arc_id,
        client=client,
        limit=limit,
        page=page,
    ).parsed


async def asyncio_detailed(
    story_arc_id: int,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> Response[
    GetIssuesForAStoryArcResponse200
    | GetIssuesForAStoryArcResponse403
    | GetIssuesForAStoryArcResponse404
    | GetIssuesForAStoryArcResponse422
    | TooManyRequestsError
    | UnauthorizedError
]:
    """Get issues in story arc reading order

     Returns live issues in reading order. Ties in issue_order are sorted by release date, then issue ID.
    Missing positions and dates sort last. meta.ordered_count is the number of live issues with a stored
    position across all pages. It is zero for an unnumbered arc. meta.has_reading_order is true when the
    positions run from 1 through the total without gaps or duplicates. Requires read:public.

    Args:
        story_arc_id (int): The story arc ID.
        limit (int | Unset): Issues per page (default 20, maximum 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetIssuesForAStoryArcResponse200 | GetIssuesForAStoryArcResponse403 | GetIssuesForAStoryArcResponse404 | GetIssuesForAStoryArcResponse422 | TooManyRequestsError | UnauthorizedError]
    """

    kwargs = _get_kwargs(
        story_arc_id=story_arc_id,
        limit=limit,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    story_arc_id: int,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    page: int | Unset = UNSET,
) -> (
    GetIssuesForAStoryArcResponse200
    | GetIssuesForAStoryArcResponse403
    | GetIssuesForAStoryArcResponse404
    | GetIssuesForAStoryArcResponse422
    | TooManyRequestsError
    | UnauthorizedError
    | None
):
    """Get issues in story arc reading order

     Returns live issues in reading order. Ties in issue_order are sorted by release date, then issue ID.
    Missing positions and dates sort last. meta.ordered_count is the number of live issues with a stored
    position across all pages. It is zero for an unnumbered arc. meta.has_reading_order is true when the
    positions run from 1 through the total without gaps or duplicates. Requires read:public.

    Args:
        story_arc_id (int): The story arc ID.
        limit (int | Unset): Issues per page (default 20, maximum 50).
        page (int | Unset): Page number; meta.last_page says where the list ends.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetIssuesForAStoryArcResponse200 | GetIssuesForAStoryArcResponse403 | GetIssuesForAStoryArcResponse404 | GetIssuesForAStoryArcResponse422 | TooManyRequestsError | UnauthorizedError
    """

    return (
        await asyncio_detailed(
            story_arc_id=story_arc_id,
            client=client,
            limit=limit,
            page=page,
        )
    ).parsed
