from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_issue_market_data_response_200_data_currency import (
    GetIssueMarketDataResponse200DataCurrency,
    check_get_issue_market_data_response_200_data_currency,
)

if TYPE_CHECKING:
    from ..models.get_issue_market_data_response_200_data_census_item import GetIssueMarketDataResponse200DataCensusItem
    from ..models.get_issue_market_data_response_200_data_estimate_type_0 import (
        GetIssueMarketDataResponse200DataEstimateType0,
    )
    from ..models.get_issue_market_data_response_200_data_price_history_item import (
        GetIssueMarketDataResponse200DataPriceHistoryItem,
    )
    from ..models.get_issue_market_data_response_200_data_prices_by_grade_item import (
        GetIssueMarketDataResponse200DataPricesByGradeItem,
    )
    from ..models.get_issue_market_data_response_200_data_values_by_variant_item import (
        GetIssueMarketDataResponse200DataValuesByVariantItem,
    )


T = TypeVar("T", bound="GetIssueMarketDataResponse200Data")


@_attrs_define
class GetIssueMarketDataResponse200Data:
    """
    Attributes:
        issue_id (int):
        market_enabled (bool): Whether the issue has market data. When false, `estimate` is null and every list is
            empty.
        currency (GetIssueMarketDataResponse200DataCurrency): The currency every computed amount is in.
        estimate (GetIssueMarketDataResponse200DataEstimateType0 | None): The estimated value range; null when the issue
            has no estimate.
        prices_by_grade (list[GetIssueMarketDataResponse200DataPricesByGradeItem]): Prices by grade for the standard
            edition: raw, each raw condition band, then the slabs.
        values_by_variant (list[GetIssueMarketDataResponse200DataValuesByVariantItem]): The sale figures of each edition
            with sales; empty when the issue has one edition.
        census (list[GetIssueMarketDataResponse200DataCensusItem]): The grading companies' census counts.
        price_history (list[GetIssueMarketDataResponse200DataPriceHistoryItem]): The last year of price snapshots,
            oldest first; empty when the issue has no price history.
    """

    issue_id: int
    market_enabled: bool
    currency: GetIssueMarketDataResponse200DataCurrency
    estimate: GetIssueMarketDataResponse200DataEstimateType0 | None
    prices_by_grade: list[GetIssueMarketDataResponse200DataPricesByGradeItem]
    values_by_variant: list[GetIssueMarketDataResponse200DataValuesByVariantItem]
    census: list[GetIssueMarketDataResponse200DataCensusItem]
    price_history: list[GetIssueMarketDataResponse200DataPriceHistoryItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_issue_market_data_response_200_data_estimate_type_0 import (
            GetIssueMarketDataResponse200DataEstimateType0,  # noqa: PLC0415
        )

        issue_id = self.issue_id

        market_enabled = self.market_enabled

        currency: str = self.currency

        estimate: dict[str, Any] | None
        if isinstance(self.estimate, GetIssueMarketDataResponse200DataEstimateType0):
            estimate = self.estimate.to_dict()
        else:
            estimate = self.estimate

        prices_by_grade = []
        for prices_by_grade_item_data in self.prices_by_grade:
            prices_by_grade_item = prices_by_grade_item_data.to_dict()
            prices_by_grade.append(prices_by_grade_item)

        values_by_variant = []
        for values_by_variant_item_data in self.values_by_variant:
            values_by_variant_item = values_by_variant_item_data.to_dict()
            values_by_variant.append(values_by_variant_item)

        census = []
        for census_item_data in self.census:
            census_item = census_item_data.to_dict()
            census.append(census_item)

        price_history = []
        for price_history_item_data in self.price_history:
            price_history_item = price_history_item_data.to_dict()
            price_history.append(price_history_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "issue_id": issue_id,
                "market_enabled": market_enabled,
                "currency": currency,
                "estimate": estimate,
                "prices_by_grade": prices_by_grade,
                "values_by_variant": values_by_variant,
                "census": census,
                "price_history": price_history,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_issue_market_data_response_200_data_census_item import (
            GetIssueMarketDataResponse200DataCensusItem,  # noqa: PLC0415
        )
        from ..models.get_issue_market_data_response_200_data_estimate_type_0 import (
            GetIssueMarketDataResponse200DataEstimateType0,  # noqa: PLC0415
        )
        from ..models.get_issue_market_data_response_200_data_price_history_item import (
            GetIssueMarketDataResponse200DataPriceHistoryItem,  # noqa: PLC0415
        )
        from ..models.get_issue_market_data_response_200_data_prices_by_grade_item import (
            GetIssueMarketDataResponse200DataPricesByGradeItem,  # noqa: PLC0415
        )
        from ..models.get_issue_market_data_response_200_data_values_by_variant_item import (
            GetIssueMarketDataResponse200DataValuesByVariantItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        issue_id = d.pop("issue_id")

        market_enabled = d.pop("market_enabled")

        currency = check_get_issue_market_data_response_200_data_currency(d.pop("currency"))

        def _parse_estimate(data: object) -> GetIssueMarketDataResponse200DataEstimateType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                estimate_type_0 = GetIssueMarketDataResponse200DataEstimateType0.from_dict(data)

                return estimate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetIssueMarketDataResponse200DataEstimateType0 | None, data)

        estimate = _parse_estimate(d.pop("estimate"))

        prices_by_grade = []
        _prices_by_grade = d.pop("prices_by_grade")
        for prices_by_grade_item_data in _prices_by_grade:
            prices_by_grade_item = GetIssueMarketDataResponse200DataPricesByGradeItem.from_dict(
                prices_by_grade_item_data
            )

            prices_by_grade.append(prices_by_grade_item)

        values_by_variant = []
        _values_by_variant = d.pop("values_by_variant")
        for values_by_variant_item_data in _values_by_variant:
            values_by_variant_item = GetIssueMarketDataResponse200DataValuesByVariantItem.from_dict(
                values_by_variant_item_data
            )

            values_by_variant.append(values_by_variant_item)

        census = []
        _census = d.pop("census")
        for census_item_data in _census:
            census_item = GetIssueMarketDataResponse200DataCensusItem.from_dict(census_item_data)

            census.append(census_item)

        price_history = []
        _price_history = d.pop("price_history")
        for price_history_item_data in _price_history:
            price_history_item = GetIssueMarketDataResponse200DataPriceHistoryItem.from_dict(price_history_item_data)

            price_history.append(price_history_item)

        get_issue_market_data_response_200_data = cls(
            issue_id=issue_id,
            market_enabled=market_enabled,
            currency=currency,
            estimate=estimate,
            prices_by_grade=prices_by_grade,
            values_by_variant=values_by_variant,
            census=census,
            price_history=price_history,
        )

        get_issue_market_data_response_200_data.additional_properties = d
        return get_issue_market_data_response_200_data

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
