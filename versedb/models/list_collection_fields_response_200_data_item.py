from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_collection_fields_response_200_data_item_choices_type_0_item import (
        ListCollectionFieldsResponse200DataItemChoicesType0Item,
    )


T = TypeVar("T", bound="ListCollectionFieldsResponse200DataItem")


@_attrs_define
class ListCollectionFieldsResponse200DataItem:
    """
    Attributes:
        id (int):
        name (str):
        type_ (str): `text`, `long_text`, `number`, `date`, `boolean` or `choice`. More may be added: skip a field whose
            type you don't know.
        position (int): The field's place in the user's order, from 1.
        choices (list[ListCollectionFieldsResponse200DataItemChoicesType0Item] | None): The choices of a `choice` field;
            null for every other type.
    """

    id: int
    name: str
    type_: str
    position: int
    choices: list[ListCollectionFieldsResponse200DataItemChoicesType0Item] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        type_ = self.type_

        position = self.position

        choices: list[dict[str, Any]] | None
        if isinstance(self.choices, list):
            choices = []
            for choices_type_0_item_data in self.choices:
                choices_type_0_item = choices_type_0_item_data.to_dict()
                choices.append(choices_type_0_item)

        else:
            choices = self.choices

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "position": position,
                "choices": choices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_collection_fields_response_200_data_item_choices_type_0_item import (
            ListCollectionFieldsResponse200DataItemChoicesType0Item,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        type_ = d.pop("type")

        position = d.pop("position")

        def _parse_choices(data: object) -> list[ListCollectionFieldsResponse200DataItemChoicesType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                choices_type_0 = []
                _choices_type_0 = data
                for choices_type_0_item_data in _choices_type_0:
                    choices_type_0_item = ListCollectionFieldsResponse200DataItemChoicesType0Item.from_dict(
                        choices_type_0_item_data
                    )

                    choices_type_0.append(choices_type_0_item)

                return choices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ListCollectionFieldsResponse200DataItemChoicesType0Item] | None, data)

        choices = _parse_choices(d.pop("choices"))

        list_collection_fields_response_200_data_item = cls(
            id=id,
            name=name,
            type_=type_,
            position=position,
            choices=choices,
        )

        list_collection_fields_response_200_data_item.additional_properties = d
        return list_collection_fields_response_200_data_item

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
