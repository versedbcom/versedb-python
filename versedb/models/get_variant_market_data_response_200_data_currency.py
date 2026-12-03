from typing import Literal

GetVariantMarketDataResponse200DataCurrency = Literal["USD"]

GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_CURRENCY_VALUES: set[GetVariantMarketDataResponse200DataCurrency] = {
    "USD",
}


def check_get_variant_market_data_response_200_data_currency(value: str) -> GetVariantMarketDataResponse200DataCurrency:
    if value in GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_CURRENCY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_VARIANT_MARKET_DATA_RESPONSE_200_DATA_CURRENCY_VALUES!r}"
    )
