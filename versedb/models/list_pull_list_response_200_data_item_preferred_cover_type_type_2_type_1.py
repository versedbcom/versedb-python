from typing import Literal

ListPullListResponse200DataItemPreferredCoverTypeType2Type1 = Literal["per_issue", "regular", "standard_and_regular"]

LIST_PULL_LIST_RESPONSE_200_DATA_ITEM_PREFERRED_COVER_TYPE_TYPE_2_TYPE_1_VALUES: set[
    ListPullListResponse200DataItemPreferredCoverTypeType2Type1
] = {
    "per_issue",
    "regular",
    "standard_and_regular",
}


def check_list_pull_list_response_200_data_item_preferred_cover_type_type_2_type_1(
    value: str,
) -> ListPullListResponse200DataItemPreferredCoverTypeType2Type1:
    if value in LIST_PULL_LIST_RESPONSE_200_DATA_ITEM_PREFERRED_COVER_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PULL_LIST_RESPONSE_200_DATA_ITEM_PREFERRED_COVER_TYPE_TYPE_2_TYPE_1_VALUES!r}"
    )
