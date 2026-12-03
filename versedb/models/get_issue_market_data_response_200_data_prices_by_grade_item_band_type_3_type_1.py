from typing import Literal

GetIssueMarketDataResponse200DataPricesByGradeItemBandType3Type1 = Literal["fn", "gd", "nm", "pr", "vf", "vg"]

GET_ISSUE_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_BAND_TYPE_3_TYPE_1_VALUES: set[
    GetIssueMarketDataResponse200DataPricesByGradeItemBandType3Type1
] = {
    "fn",
    "gd",
    "nm",
    "pr",
    "vf",
    "vg",
}


def check_get_issue_market_data_response_200_data_prices_by_grade_item_band_type_3_type_1(
    value: str,
) -> GetIssueMarketDataResponse200DataPricesByGradeItemBandType3Type1:
    if value in GET_ISSUE_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_BAND_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ISSUE_MARKET_DATA_RESPONSE_200_DATA_PRICES_BY_GRADE_ITEM_BAND_TYPE_3_TYPE_1_VALUES!r}"
    )
