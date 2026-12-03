from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetIssueMarketDataResponse200DataEstimateType0TrustType0")


@_attrs_define
class GetIssueMarketDataResponse200DataEstimateType0TrustType0:
    """The sales behind the estimate; null until a sale backs it.

    Attributes:
        sales_count (int): The sales behind the estimate.
        window_days (int): The days of sales the estimate covers.
        most_recent_sale_date (None | str): The day of the most recent sale.
    """

    sales_count: int
    window_days: int
    most_recent_sale_date: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sales_count = self.sales_count

        window_days = self.window_days

        most_recent_sale_date: None | str
        most_recent_sale_date = self.most_recent_sale_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sales_count": sales_count,
                "window_days": window_days,
                "most_recent_sale_date": most_recent_sale_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sales_count = d.pop("sales_count")

        window_days = d.pop("window_days")

        def _parse_most_recent_sale_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        most_recent_sale_date = _parse_most_recent_sale_date(d.pop("most_recent_sale_date"))

        get_issue_market_data_response_200_data_estimate_type_0_trust_type_0 = cls(
            sales_count=sales_count,
            window_days=window_days,
            most_recent_sale_date=most_recent_sale_date,
        )

        get_issue_market_data_response_200_data_estimate_type_0_trust_type_0.additional_properties = d
        return get_issue_market_data_response_200_data_estimate_type_0_trust_type_0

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
