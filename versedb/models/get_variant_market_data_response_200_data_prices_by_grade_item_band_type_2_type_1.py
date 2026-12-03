from typing import Literal

GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1 = Literal["fn", "gd", "nm", "pr", "vf", "vg"]

GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_BAND_TYPE_2_TYPE_1_VALUES: set[
    GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1
] = {
    "fn",
    "gd",
    "nm",
    "pr",
    "vf",
    "vg",
}


def check_get_variant_market_data_response_200_data_prices_by_grade_item_band_type_2_type_1(
    value: str,
) -> GetVariantMarketDataResponse200DataPricesByGradeItemBandType2Type1:
    if value in GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_BAND_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_BAND_TYPE_2_TYPE_1_VALUES!r}"
    )
