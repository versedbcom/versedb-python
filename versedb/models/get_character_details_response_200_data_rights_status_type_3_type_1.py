from typing import Literal

GetCharacterDetailsResponse200DataRightsStatusType3Type1 = Literal["company_licensed", "creator_owned", "public_domain"]

GET_CHARACTER_DETAILS_RESPONSE_200_DATA_RIGHTS_STATUS_TYPE_3_TYPE_1_VALUES: set[
    GetCharacterDetailsResponse200DataRightsStatusType3Type1
] = {
    "company_licensed",
    "creator_owned",
    "public_domain",
}


def check_get_character_details_response_200_data_rights_status_type_3_type_1(
    value: str,
) -> GetCharacterDetailsResponse200DataRightsStatusType3Type1:
    if value in GET_CHARACTER_DETAILS_RESPONSE_200_DATA_RIGHTS_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_CHARACTER_DETAILS_RESPONSE_200_DATA_RIGHTS_STATUS_TYPE_3_TYPE_1_VALUES!r}"
    )
