from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_issue_market_data_response_200_data_estimate_type_0_trust_type_0 import (
        GetIssueMarketDataResponse200DataEstimateType0TrustType0,
    )


T = TypeVar("T", bound="GetIssueMarketDataResponse200DataEstimateType0")


@_attrs_define
class GetIssueMarketDataResponse200DataEstimateType0:
    """The estimated value range; null when the issue has no estimate.

    Attributes:
        low (float | None): The low estimate.
        mid (float | None): The middle estimate.
        high (float | None): The high estimate.
        trend_percent (float | None): The newest price snapshot's trend, in percent.
        trust (GetIssueMarketDataResponse200DataEstimateType0TrustType0 | None): The sales behind the estimate; null
            until a sale backs it.
    """

    low: float | None
    mid: float | None
    high: float | None
    trend_percent: float | None
    trust: GetIssueMarketDataResponse200DataEstimateType0TrustType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_issue_market_data_response_200_data_estimate_type_0_trust_type_0 import (
            GetIssueMarketDataResponse200DataEstimateType0TrustType0,  # noqa: PLC0415
        )

        low: float | None
        low = self.low

        mid: float | None
        mid = self.mid

        high: float | None
        high = self.high

        trend_percent: float | None
        trend_percent = self.trend_percent

        trust: dict[str, Any] | None
        if isinstance(self.trust, GetIssueMarketDataResponse200DataEstimateType0TrustType0):
            trust = self.trust.to_dict()
        else:
            trust = self.trust

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "low": low,
                "mid": mid,
                "high": high,
                "trend_percent": trend_percent,
                "trust": trust,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_issue_market_data_response_200_data_estimate_type_0_trust_type_0 import (
            GetIssueMarketDataResponse200DataEstimateType0TrustType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_low(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        low = _parse_low(d.pop("low"))

        def _parse_mid(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        mid = _parse_mid(d.pop("mid"))

        def _parse_high(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        high = _parse_high(d.pop("high"))

        def _parse_trend_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        trend_percent = _parse_trend_percent(d.pop("trend_percent"))

        def _parse_trust(data: object) -> GetIssueMarketDataResponse200DataEstimateType0TrustType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trust_type_0 = GetIssueMarketDataResponse200DataEstimateType0TrustType0.from_dict(data)

                return trust_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetIssueMarketDataResponse200DataEstimateType0TrustType0 | None, data)

        trust = _parse_trust(d.pop("trust"))

        get_issue_market_data_response_200_data_estimate_type_0 = cls(
            low=low,
            mid=mid,
            high=high,
            trend_percent=trend_percent,
            trust=trust,
        )

        get_issue_market_data_response_200_data_estimate_type_0.additional_properties = d
        return get_issue_market_data_response_200_data_estimate_type_0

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
