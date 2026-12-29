from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MarkTheCopysOpenLoanReturnedResponse200DataCustomFieldsItem")


@_attrs_define
class MarkTheCopysOpenLoanReturnedResponse200DataCustomFieldsItem:
    """
    Attributes:
        id (int):
        name (str):
        type_ (str): `text`, `long_text`, `number`, `date`, `boolean` or `choice`. More may be added: skip a field whose
            type you don't know.
        value (bool | float | str): A number for `number`, true or false for `boolean`, YYYY-MM-DD for `date`, the
            choice's name for `choice`, else text. Always text, a number or a boolean, whatever type is added.
        choice_id (None | str): The ID of the choice, which outlasts a rename; null for every other type.
    """

    id: int
    name: str
    type_: str
    value: bool | float | str
    choice_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        type_ = self.type_

        value: bool | float | str
        value = self.value

        choice_id: None | str
        choice_id = self.choice_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "value": value,
                "choice_id": choice_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        type_ = d.pop("type")

        def _parse_value(data: object) -> bool | float | str:
            return cast(bool | float | str, data)

        value = _parse_value(d.pop("value"))

        def _parse_choice_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        choice_id = _parse_choice_id(d.pop("choice_id"))

        mark_the_copys_open_loan_returned_response_200_data_custom_fields_item = cls(
            id=id,
            name=name,
            type_=type_,
            value=value,
            choice_id=choice_id,
        )

        mark_the_copys_open_loan_returned_response_200_data_custom_fields_item.additional_properties = d
        return mark_the_copys_open_loan_returned_response_200_data_custom_fields_item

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
