from typing import Literal

ListCharactersResponse200DataItemRightsStatusType3Type1 = Literal["company_licensed", "creator_owned", "public_domain"]

LIST_CHARACTERS_RESPONSE_200_DATA_ITEM_RIGHTS_STATUS_TYPE_3_TYPE_1_VALUES: set[
    ListCharactersResponse200DataItemRightsStatusType3Type1
] = {
    "company_licensed",
    "creator_owned",
    "public_domain",
}


def check_list_characters_response_200_data_item_rights_status_type_3_type_1(
    value: str,
) -> ListCharactersResponse200DataItemRightsStatusType3Type1:
    if value in LIST_CHARACTERS_RESPONSE_200_DATA_ITEM_RIGHTS_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CHARACTERS_RESPONSE_200_DATA_ITEM_RIGHTS_STATUS_TYPE_3_TYPE_1_VALUES!r}"
    )
