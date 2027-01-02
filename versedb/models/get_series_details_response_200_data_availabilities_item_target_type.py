from typing import Literal

GetSeriesDetailsResponse200DataAvailabilitiesItemTargetType = Literal["Issue", "IssueVariant"]

GET_SERIES_DETAILS_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES: set[
    GetSeriesDetailsResponse200DataAvailabilitiesItemTargetType
] = {
    "Issue",
    "IssueVariant",
}


def check_get_series_details_response_200_data_availabilities_item_target_type(
    value: str,
) -> GetSeriesDetailsResponse200DataAvailabilitiesItemTargetType:
    if value in GET_SERIES_DETAILS_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_SERIES_DETAILS_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES!r}"
    )
