from typing import Literal

GetVariantMarketDataResponse200DataPricesByGradeItemKind = Literal["raw", "raw_band", "slab"]

GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_KIND_VALUES: set[
    GetVariantMarketDataResponse200DataPricesByGradeItemKind
] = {
    "raw",
    "raw_band",
    "slab",
}


def check_get_variant_market_data_response_200_data_prices_by_grade_item_kind(
    value: str,
) -> GetVariantMarketDataResponse200DataPricesByGradeItemKind:
    if value in GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_KIND_VALUES!r}"
    )
