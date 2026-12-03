from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetVariantMarketDataResponse200DataValuesType0")


@_attrs_define
class GetVariantMarketDataResponse200DataValuesType0:
    """The variant's sale figures; null when it has no sales.

    Attributes:
        last_sale_price (float | None): The most recent sale price.
        last_sale_currency (None | str): The most recent sale's currency; null when there is no last sale price.
        last_sale_date (None | str): The day of the most recent sale.
        avg_30d (float | None): Average sale price over the last 30 days.
        avg_60d (float | None): Average sale price over the last 60 days.
        avg_1y (float | None): Average sale price over the last year.
        sales_count (int): The sales behind these figures.
    """

    last_sale_price: float | None
    last_sale_currency: None | str
    last_sale_date: None | str
    avg_30d: float | None
    avg_60d: float | None
    avg_1y: float | None
    sales_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_sale_price: float | None
        last_sale_price = self.last_sale_price

        last_sale_currency: None | str
        last_sale_currency = self.last_sale_currency

        last_sale_date: None | str
        last_sale_date = self.last_sale_date

        avg_30d: float | None
        avg_30d = self.avg_30d

        avg_60d: float | None
        avg_60d = self.avg_60d

        avg_1y: float | None
        avg_1y = self.avg_1y

        sales_count = self.sales_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "last_sale_price": last_sale_price,
                "last_sale_currency": last_sale_currency,
                "last_sale_date": last_sale_date,
                "avg_30d": avg_30d,
                "avg_60d": avg_60d,
                "avg_1y": avg_1y,
                "sales_count": sales_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_last_sale_price(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        last_sale_price = _parse_last_sale_price(d.pop("last_sale_price"))

        def _parse_last_sale_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_sale_currency = _parse_last_sale_currency(d.pop("last_sale_currency"))

        def _parse_last_sale_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_sale_date = _parse_last_sale_date(d.pop("last_sale_date"))

        def _parse_avg_30d(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        avg_30d = _parse_avg_30d(d.pop("avg_30d"))

        def _parse_avg_60d(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        avg_60d = _parse_avg_60d(d.pop("avg_60d"))

        def _parse_avg_1y(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        avg_1y = _parse_avg_1y(d.pop("avg_1y"))

        sales_count = d.pop("sales_count")

        get_variant_market_data_response_200_data_values_type_0 = cls(
            last_sale_price=last_sale_price,
            last_sale_currency=last_sale_currency,
            last_sale_date=last_sale_date,
            avg_30d=avg_30d,
            avg_60d=avg_60d,
            avg_1y=avg_1y,
            sales_count=sales_count,
        )

        get_variant_market_data_response_200_data_values_type_0.additional_properties = d
        return get_variant_market_data_response_200_data_values_type_0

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
