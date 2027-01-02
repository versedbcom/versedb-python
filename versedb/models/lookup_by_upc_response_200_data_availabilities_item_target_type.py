from typing import Literal

LookupByUpcResponse200DataAvailabilitiesItemTargetType = Literal["Issue", "IssueVariant"]

LOOKUP_BY_UPC_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES: set[
    LookupByUpcResponse200DataAvailabilitiesItemTargetType
] = {
    "Issue",
    "IssueVariant",
}


def check_lookup_by_upc_response_200_data_availabilities_item_target_type(
    value: str,
) -> LookupByUpcResponse200DataAvailabilitiesItemTargetType:
    if value in LOOKUP_BY_UPC_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LOOKUP_BY_UPC_RESPONSE_200_DATA_AVAILABILITIES_ITEM_TARGET_TYPE_VALUES!r}"
    )
