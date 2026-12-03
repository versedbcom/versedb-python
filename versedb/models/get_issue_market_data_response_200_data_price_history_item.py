from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetIssueMarketDataResponse200DataPriceHistoryItem")


@_attrs_define
class GetIssueMarketDataResponse200DataPriceHistoryItem:
    """
    Attributes:
        date (str): The snapshot's day.
        avg_price (float): The average sale price, in USD.
        sales_count (int):
        grade_type (None | str): `raw`, or the grading company the snapshot prices.
        grade_value (float | None): The grade a graded snapshot prices; null for raw.
    """

    date: str
    avg_price: float
    sales_count: int
    grade_type: None | str
    grade_value: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        avg_price = self.avg_price

        sales_count = self.sales_count

        grade_type: None | str
        grade_type = self.grade_type

        grade_value: float | None
        grade_value = self.grade_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "avg_price": avg_price,
                "sales_count": sales_count,
                "grade_type": grade_type,
                "grade_value": grade_value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date")

        avg_price = d.pop("avg_price")

        sales_count = d.pop("sales_count")

        def _parse_grade_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        grade_type = _parse_grade_type(d.pop("grade_type"))

        def _parse_grade_value(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        grade_value = _parse_grade_value(d.pop("grade_value"))

        get_issue_market_data_response_200_data_price_history_item = cls(
            date=date,
            avg_price=avg_price,
            sales_count=sales_count,
            grade_type=grade_type,
            grade_value=grade_value,
        )

        get_issue_market_data_response_200_data_price_history_item.additional_properties = d
        return get_issue_market_data_response_200_data_price_history_item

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
