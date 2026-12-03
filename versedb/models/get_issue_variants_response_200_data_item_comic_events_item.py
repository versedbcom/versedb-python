from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetIssueVariantsResponse200DataItemComicEventsItem")


@_attrs_define
class GetIssueVariantsResponse200DataItemComicEventsItem:
    """
    Attributes:
        id (int):
        name (str):
        slug (None | str):
        type_ (None | str): exclusive, featured, debut, signing_edition, limited_edition, promotion or other.
        label (str): The convention and the type in English.
        print_run (int | None): This cover's print run.
        notes (None | str):
    """

    id: int
    name: str
    slug: None | str
    type_: None | str
    label: str
    print_run: int | None
    notes: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        slug: None | str
        slug = self.slug

        type_: None | str
        type_ = self.type_

        label = self.label

        print_run: int | None
        print_run = self.print_run

        notes: None | str
        notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "type": type_,
                "label": label,
                "print_run": print_run,
                "notes": notes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_slug(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        slug = _parse_slug(d.pop("slug"))

        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))

        label = d.pop("label")

        def _parse_print_run(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        print_run = _parse_print_run(d.pop("print_run"))

        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))

        get_issue_variants_response_200_data_item_comic_events_item = cls(
            id=id,
            name=name,
            slug=slug,
            type_=type_,
            label=label,
            print_run=print_run,
            notes=notes,
        )

        get_issue_variants_response_200_data_item_comic_events_item.additional_properties = d
        return get_issue_variants_response_200_data_item_comic_events_item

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
