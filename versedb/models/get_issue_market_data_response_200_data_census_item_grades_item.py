from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetIssueMarketDataResponse200DataCensusItemGradesItem")


@_attrs_define
class GetIssueMarketDataResponse200DataCensusItemGradesItem:
    """
    Attributes:
        grade (float):
        population (int):
    """

    grade: float
    population: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grade = self.grade

        population = self.population

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grade": grade,
                "population": population,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        grade = d.pop("grade")

        population = d.pop("population")

        get_issue_market_data_response_200_data_census_item_grades_item = cls(
            grade=grade,
            population=population,
        )

        get_issue_market_data_response_200_data_census_item_grades_item.additional_properties = d
        return get_issue_market_data_response_200_data_census_item_grades_item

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
