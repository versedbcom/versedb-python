from typing import Literal

GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1 = Literal[
    "company_licensed", "creator_owned", "public_domain"
]

GET_CHARACTERS_FOR_A_SPECIFIC_TEAMMEMBERS_RESPONSE_200_DATA_ITEM_RIGHTS_STATUS_TYPE_2_TYPE_1_VALUES: set[
    GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1
] = {
    "company_licensed",
    "creator_owned",
    "public_domain",
}


def check_get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_2_type_1(
    value: str,
) -> GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1:
    if value in GET_CHARACTERS_FOR_A_SPECIFIC_TEAMMEMBERS_RESPONSE_200_DATA_ITEM_RIGHTS_STATUS_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CHARACTERS_FOR_A_SPECIFIC_TEAMMEMBERS_RESPONSE_200_DATA_ITEM_RIGHTS_STATUS_TYPE_2_TYPE_1_VALUES!r}"
    )
