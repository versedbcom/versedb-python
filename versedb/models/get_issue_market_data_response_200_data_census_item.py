from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_issue_market_data_response_200_data_census_item_grades_item import (
        GetIssueMarketDataResponse200DataCensusItemGradesItem,
    )


T = TypeVar("T", bound="GetIssueMarketDataResponse200DataCensusItem")


@_attrs_define
class GetIssueMarketDataResponse200DataCensusItem:
    """
    Attributes:
        company (str): The grading company's code.
        total_graded (int):
        updated_at (None | str): The day the census was read.
        grades (list[GetIssueMarketDataResponse200DataCensusItemGradesItem]): The population at each grade, highest
            grade first.
    """

    company: str
    total_graded: int
    updated_at: None | str
    grades: list[GetIssueMarketDataResponse200DataCensusItemGradesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company = self.company

        total_graded = self.total_graded

        updated_at: None | str
        updated_at = self.updated_at

        grades = []
        for grades_item_data in self.grades:
            grades_item = grades_item_data.to_dict()
            grades.append(grades_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "company": company,
                "total_graded": total_graded,
                "updated_at": updated_at,
                "grades": grades,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_issue_market_data_response_200_data_census_item_grades_item import (
            GetIssueMarketDataResponse200DataCensusItemGradesItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        company = d.pop("company")

        total_graded = d.pop("total_graded")

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updated_at"))

        grades = []
        _grades = d.pop("grades")
        for grades_item_data in _grades:
            grades_item = GetIssueMarketDataResponse200DataCensusItemGradesItem.from_dict(grades_item_data)

            grades.append(grades_item)

        get_issue_market_data_response_200_data_census_item = cls(
            company=company,
            total_graded=total_graded,
            updated_at=updated_at,
            grades=grades,
        )

        get_issue_market_data_response_200_data_census_item.additional_properties = d
        return get_issue_market_data_response_200_data_census_item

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
