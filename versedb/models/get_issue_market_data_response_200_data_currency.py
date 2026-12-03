from typing import Literal

GetIssueMarketDataResponse200DataCurrency = Literal["USD"]

GET_ISSUE_MARKET_DATA_RESPONSE_200_DATA_CURRENCY_VALUES: set[GetIssueMarketDataResponse200DataCurrency] = {
    "USD",
}


def check_get_issue_market_data_response_200_data_currency(value: str) -> GetIssueMarketDataResponse200DataCurrency:
    if value in GET_ISSUE_MARKET_DATA_RESPONSE_200_DATA_CURRENCY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ISSUE_MARKET_DATA_RESPONSE_200_DATA_CURRENCY_VALUES!r}"
    )
