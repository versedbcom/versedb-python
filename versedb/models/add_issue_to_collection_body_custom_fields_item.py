from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AddIssueToCollectionBodyCustomFieldsItem")


@_attrs_define
class AddIssueToCollectionBodyCustomFieldsItem:
    """
    Attributes:
        id (int): The field's ID, from `GET /user/collection-fields`.
        value (bool | float | None | str): The value, or null to clear it. A choice takes its ID, or its name whatever
            the capitals, as text; an archived choice is taken only where the copy holds it.
    """

    id: int
    value: bool | float | None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        value: bool | float | None | str
        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_value(data: object) -> bool | float | None | str:
            if data is None:
                return data
            return cast(bool | float | None | str, data)

        value = _parse_value(d.pop("value"))

        add_issue_to_collection_body_custom_fields_item = cls(
            id=id,
            value=value,
        )

        add_issue_to_collection_body_custom_fields_item.additional_properties = d
        return add_issue_to_collection_body_custom_fields_item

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
