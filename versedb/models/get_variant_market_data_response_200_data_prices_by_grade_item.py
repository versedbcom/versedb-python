from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_variant_market_data_response_200_data_prices_by_grade_item_band_type_1 import (
    GetVariantMarketDataResponse200DataPricesByGradeItemBandType1,
    check_get_variant_market_data_response_200_data_prices_by_grade_item_band_type_1,
)
from ..models.get_variant_market_data_response_200_data_prices_by_grade_item_band_type_2_type_1 import (
    GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1,
    check_get_variant_market_data_response_200_data_prices_by_grade_item_band_type_2_type_1,
)
from ..models.get_variant_market_data_response_200_data_prices_by_grade_item_band_type_3_type_1 import (
    GetVariantMarketDataResponse200DataPricesByGradeItemBandType3Type1,
    check_get_variant_market_data_response_200_data_prices_by_grade_item_band_type_3_type_1,
)
from ..models.get_variant_market_data_response_200_data_prices_by_grade_item_kind import (
    GetVariantMarketDataResponse200DataPricesByGradeItemKind,
    check_get_variant_market_data_response_200_data_prices_by_grade_item_kind,
)

T = TypeVar("T", bound="GetVariantMarketDataResponse200DataPricesByGradeItem")


@_attrs_define
class GetVariantMarketDataResponse200DataPricesByGradeItem:
    """
    Attributes:
        kind (GetVariantMarketDataResponse200DataPricesByGradeItemKind): `raw`: every ungraded sale. `raw_band`: the
            ungraded sales in one condition band. `slab`: one grading company at one grade.
        company (None | str): The grading company's code (`cgc`, `cbcs`, `psa`, `pgx`) on a `slab` row; null on raw
            rows.
        grade (float | None): The numeric grade on a `slab` row; null on raw rows.
        band (GetVariantMarketDataResponse200DataPricesByGradeItemBandType1 |
            GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1 |
            GetVariantMarketDataResponse200DataPricesByGradeItemBandType3Type1 | None): The condition band on a `raw_band`
            row, near mint (`nm`) to poor (`pr`); null on the other rows.
        grade_min (float | None): The band's lowest grade on a `raw_band` row; null on the other rows.
        grade_max (float | None): The band's highest grade on a `raw_band` row; null on the other rows.
        census_population (int | None): The grading company's census count at this grade, when it publishes one.
        fmv (float | None): Fair market value.
        fmv_30d (float | None): Fair market value over the last 30 days.
        trend_percent (float | None): The price trend, in percent.
        last_sale_price (float | None): The most recent sale price.
        last_sale_currency (None | str): The most recent sale's currency; null when there is no last sale price.
        last_sale_date (None | str): The day of the most recent sale.
        avg_30d (float | None): Average sale price over the last 30 days.
        avg_60d (float | None): Average sale price over the last 60 days.
        avg_1y (float | None): Average sale price over the last year.
    """

    kind: GetVariantMarketDataResponse200DataPricesByGradeItemKind
    company: None | str
    grade: float | None
    band: (
        GetVariantMarketDataResponse200DataPricesByGradeItemBandType1
        | GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1
        | GetVariantMarketDataResponse200DataPricesByGradeItemBandType3Type1
        | None
    )
    grade_min: float | None
    grade_max: float | None
    census_population: int | None
    fmv: float | None
    fmv_30d: float | None
    trend_percent: float | None
    last_sale_price: float | None
    last_sale_currency: None | str
    last_sale_date: None | str
    avg_30d: float | None
    avg_60d: float | None
    avg_1y: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        company: None | str
        company = self.company

        grade: float | None
        grade = self.grade

        band: None | str
        if isinstance(self.band, str):
            band = self.band
        elif isinstance(self.band, str):
            band = self.band
        elif isinstance(self.band, str):
            band = self.band
        else:
            band = self.band

        grade_min: float | None
        grade_min = self.grade_min

        grade_max: float | None
        grade_max = self.grade_max

        census_population: int | None
        census_population = self.census_population

        fmv: float | None
        fmv = self.fmv

        fmv_30d: float | None
        fmv_30d = self.fmv_30d

        trend_percent: float | None
        trend_percent = self.trend_percent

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "company": company,
                "grade": grade,
                "band": band,
                "grade_min": grade_min,
                "grade_max": grade_max,
                "census_population": census_population,
                "fmv": fmv,
                "fmv_30d": fmv_30d,
                "trend_percent": trend_percent,
                "last_sale_price": last_sale_price,
                "last_sale_currency": last_sale_currency,
                "last_sale_date": last_sale_date,
                "avg_30d": avg_30d,
                "avg_60d": avg_60d,
                "avg_1y": avg_1y,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_get_variant_market_data_response_200_data_prices_by_grade_item_kind(d.pop("kind"))

        def _parse_company(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        company = _parse_company(d.pop("company"))

        def _parse_grade(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        grade = _parse_grade(d.pop("grade"))

        def _parse_band(
            data: object,
        ) -> (
            GetVariantMarketDataResponse200DataPricesByGradeItemBandType1
            | GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1
            | GetVariantMarketDataResponse200DataPricesByGradeItemBandType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                band_type_1 = check_get_variant_market_data_response_200_data_prices_by_grade_item_band_type_1(data)

                return band_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                band_type_2_type_1 = (
                    check_get_variant_market_data_response_200_data_prices_by_grade_item_band_type_2_type_1(data)
                )

                return band_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                band_type_3_type_1 = (
                    check_get_variant_market_data_response_200_data_prices_by_grade_item_band_type_3_type_1(data)
                )

                return band_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetVariantMarketDataResponse200DataPricesByGradeItemBandType1
                | GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1
                | GetVariantMarketDataResponse200DataPricesByGradeItemBandType3Type1
                | None,
                data,
            )

        band = _parse_band(d.pop("band"))

        def _parse_grade_min(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        grade_min = _parse_grade_min(d.pop("grade_min"))

        def _parse_grade_max(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        grade_max = _parse_grade_max(d.pop("grade_max"))

        def _parse_census_population(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        census_population = _parse_census_population(d.pop("census_population"))

        def _parse_fmv(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        fmv = _parse_fmv(d.pop("fmv"))

        def _parse_fmv_30d(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        fmv_30d = _parse_fmv_30d(d.pop("fmv_30d"))

        def _parse_trend_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        trend_percent = _parse_trend_percent(d.pop("trend_percent"))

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

        get_variant_market_data_response_200_data_prices_by_grade_item = cls(
            kind=kind,
            company=company,
            grade=grade,
            band=band,
            grade_min=grade_min,
            grade_max=grade_max,
            census_population=census_population,
            fmv=fmv,
            fmv_30d=fmv_30d,
            trend_percent=trend_percent,
            last_sale_price=last_sale_price,
            last_sale_currency=last_sale_currency,
            last_sale_date=last_sale_date,
            avg_30d=avg_30d,
            avg_60d=avg_60d,
            avg_1y=avg_1y,
        )

        get_variant_market_data_response_200_data_prices_by_grade_item.additional_properties = d
        return get_variant_market_data_response_200_data_prices_by_grade_item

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
