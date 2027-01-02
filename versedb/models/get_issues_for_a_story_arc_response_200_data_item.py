from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_issues_for_a_story_arc_response_200_data_item_series_type_0 import (
        GetIssuesForAStoryArcResponse200DataItemSeriesType0,
    )


T = TypeVar("T", bound="GetIssuesForAStoryArcResponse200DataItem")


@_attrs_define
class GetIssuesForAStoryArcResponse200DataItem:
    """
    Attributes:
        id (int):
        issue_number (None | str):
        release_date (None | str):
        image_url (None | str):
        cover_nsfw (bool):
        series (GetIssuesForAStoryArcResponse200DataItemSeriesType0 | None):
        issue_order (int | None):
        is_prologue (bool):
        is_epilogue (bool):
        is_tie_in (bool):
    """

    id: int
    issue_number: None | str
    release_date: None | str
    image_url: None | str
    cover_nsfw: bool
    series: GetIssuesForAStoryArcResponse200DataItemSeriesType0 | None
    issue_order: int | None
    is_prologue: bool
    is_epilogue: bool
    is_tie_in: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_issues_for_a_story_arc_response_200_data_item_series_type_0 import (
            GetIssuesForAStoryArcResponse200DataItemSeriesType0,  # noqa: PLC0415
        )

        id = self.id

        issue_number: None | str
        issue_number = self.issue_number

        release_date: None | str
        release_date = self.release_date

        image_url: None | str
        image_url = self.image_url

        cover_nsfw = self.cover_nsfw

        series: dict[str, Any] | None
        if isinstance(self.series, GetIssuesForAStoryArcResponse200DataItemSeriesType0):
            series = self.series.to_dict()
        else:
            series = self.series

        issue_order: int | None
        issue_order = self.issue_order

        is_prologue = self.is_prologue

        is_epilogue = self.is_epilogue

        is_tie_in = self.is_tie_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "issue_number": issue_number,
                "release_date": release_date,
                "image_url": image_url,
                "cover_nsfw": cover_nsfw,
                "series": series,
                "issue_order": issue_order,
                "is_prologue": is_prologue,
                "is_epilogue": is_epilogue,
                "is_tie_in": is_tie_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_issues_for_a_story_arc_response_200_data_item_series_type_0 import (
            GetIssuesForAStoryArcResponse200DataItemSeriesType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_issue_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        issue_number = _parse_issue_number(d.pop("issue_number"))

        def _parse_release_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        release_date = _parse_release_date(d.pop("release_date"))

        def _parse_image_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        image_url = _parse_image_url(d.pop("image_url"))

        cover_nsfw = d.pop("cover_nsfw")

        def _parse_series(data: object) -> GetIssuesForAStoryArcResponse200DataItemSeriesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                series_type_0 = GetIssuesForAStoryArcResponse200DataItemSeriesType0.from_dict(data)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetIssuesForAStoryArcResponse200DataItemSeriesType0 | None, data)

        series = _parse_series(d.pop("series"))

        def _parse_issue_order(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        issue_order = _parse_issue_order(d.pop("issue_order"))

        is_prologue = d.pop("is_prologue")

        is_epilogue = d.pop("is_epilogue")

        is_tie_in = d.pop("is_tie_in")

        get_issues_for_a_story_arc_response_200_data_item = cls(
            id=id,
            issue_number=issue_number,
            release_date=release_date,
            image_url=image_url,
            cover_nsfw=cover_nsfw,
            series=series,
            issue_order=issue_order,
            is_prologue=is_prologue,
            is_epilogue=is_epilogue,
            is_tie_in=is_tie_in,
        )

        get_issues_for_a_story_arc_response_200_data_item.additional_properties = d
        return get_issues_for_a_story_arc_response_200_data_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
