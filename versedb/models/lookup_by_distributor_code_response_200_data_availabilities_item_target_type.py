from typing import Literal

LookupByDistributorCodeResponse200DataAvailabilitiesItemTargetType = Literal["Issue", "IssueVariant"]

LOOKUP_BY_DISTRIBUTOR_CODE_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES: set[
    LookupByDistributorCodeResponse200DataAvailabilitiesItemTargetType
] = {
    "Issue",
    "IssueVariant",
}


def check_lookup_by_distributor_code_response_200_data_availabilities_item_target_type(
    value: str,
) -> LookupByDistributorCodeResponse200DataAvailabilitiesItemTargetType:
    if value in LOOKUP_BY_DISTRIBUTOR_CODE_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LOOKUP_BY_DISTRIBUTOR_CODE_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES!r}"
    )
