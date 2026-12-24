from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_variant_market_data_response_200_data_currency import (
    GetVariantMarketDataResponse200DataCurrency,
    check_get_variant_market_data_response_200_data_currency,
)

if TYPE_CHECKING:
    from ..models.get_variant_market_data_response_200_data_prices_by_grade_item import (
        GetVariantMarketDataResponse200DataPricesByGradeItem,
    )
    from ..models.get_variant_market_data_response_200_data_values_type_0 import (
        GetVariantMarketDataResponse200DataValuesType0,
    )


T = TypeVar("T", bound="GetVariantMarketDataResponse200Data")


@_attrs_define
class GetVariantMarketDataResponse200Data:
    """
    Attributes:
        issue_id (int):
        variant_id (int):
        market_enabled (bool): Whether the variant's issue has market data. When false, its sale figures are null and
            its prices by grade are empty.
        currency (GetVariantMarketDataResponse200DataCurrency): The currency every computed amount is in.
        values (GetVariantMarketDataResponse200DataValuesType0 | None): The variant's sale figures; null when it has no
            sales.
        prices_by_grade (list[GetVariantMarketDataResponse200DataPricesByGradeItem]): Prices by grade for the variant's
            own sales: raw, each raw condition band, then the slabs.
    """

    issue_id: int
    variant_id: int
    market_enabled: bool
    currency: GetVariantMarketDataResponse200DataCurrency
    values: GetVariantMarketDataResponse200DataValuesType0 | None
    prices_by_grade: list[GetVariantMarketDataResponse200DataPricesByGradeItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_variant_market_data_response_200_data_values_type_0 import (
            GetVariantMarketDataResponse200DataValuesType0,  # noqa: PLC0415
        )

        issue_id = self.issue_id

        variant_id = self.variant_id

        market_enabled = self.market_enabled

        currency: str = self.currency

        values: dict[str, Any] | None
        if isinstance(self.values, GetVariantMarketDataResponse200DataValuesType0):
            values = self.values.to_dict()
        else:
            values = self.values

        prices_by_grade = []
        for prices_by_grade_item_data in self.prices_by_grade:
            prices_by_grade_item = prices_by_grade_item_data.to_dict()
            prices_by_grade.append(prices_by_grade_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "issue_id": issue_id,
                "variant_id": variant_id,
                "market_enabled": market_enabled,
                "currency": currency,
                "values": values,
                "prices_by_grade": prices_by_grade,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_variant_market_data_response_200_data_prices_by_grade_item import (
            GetVariantMarketDataResponse200DataPricesByGradeItem,  # noqa: PLC0415
        )
        from ..models.get_variant_market_data_response_200_data_values_type_0 import (
            GetVariantMarketDataResponse200DataValuesType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        issue_id = d.pop("issue_id")

        variant_id = d.pop("variant_id")

        market_enabled = d.pop("market_enabled")

        currency = check_get_variant_market_data_response_200_data_currency(d.pop("currency"))

        def _parse_values(data: object) -> GetVariantMarketDataResponse200DataValuesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                values_type_0 = GetVariantMarketDataResponse200DataValuesType0.from_dict(data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetVariantMarketDataResponse200DataValuesType0 | None, data)

        values = _parse_values(d.pop("values"))

        prices_by_grade = []
        _prices_by_grade = d.pop("prices_by_grade")
        for prices_by_grade_item_data in _prices_by_grade:
            prices_by_grade_item = GetVariantMarketDataResponse200DataPricesByGradeItem.from_dict(
                prices_by_grade_item_data
            )

            prices_by_grade.append(prices_by_grade_item)

        get_variant_market_data_response_200_data = cls(
            issue_id=issue_id,
            variant_id=variant_id,
            market_enabled=market_enabled,
            currency=currency,
            values=values,
            prices_by_grade=prices_by_grade,
        )

        get_variant_market_data_response_200_data.additional_properties = d
        return get_variant_market_data_response_200_data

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
