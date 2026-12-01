from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_1 import (
    GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType1,
    check_get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_1,
)
from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_2_type_1 import (
    GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1,
    check_get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_2_type_1,
)
from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_3_type_1 import (
    GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType3Type1,
    check_get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_3_type_1,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_aliases_i18n import (
        GetCharactersForASpecificTeammembersResponse200DataItemAliasesI18N,
    )
    from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_images_type_0 import (
        GetCharactersForASpecificTeammembersResponse200DataItemImagesType0,
    )
    from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_name_i18n import (
        GetCharactersForASpecificTeammembersResponse200DataItemNameI18N,
    )
    from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_real_name_i18n import (
        GetCharactersForASpecificTeammembersResponse200DataItemRealNameI18N,
    )


T = TypeVar("T", bound="GetCharactersForASpecificTeammembersResponse200DataItem")


@_attrs_define
class GetCharactersForASpecificTeammembersResponse200DataItem:
    """
    Attributes:
        id (int):
        name (None | str):
        slug (None | str):
        real_name (None | str):
        aliases (list[str]):
        race (None | str):
        image_url (None | str):
        images (GetCharactersForASpecificTeammembersResponse200DataItemImagesType0 | None):
        appearances_count (int):
        is_real_person (bool): True for a real person who appears in comics, not a fictional character.
        rights_status (GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType1 |
            GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1 |
            GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType3Type1 | None): Who holds the character's
            rights when its publisher doesn't: the creator, a licensor, or no one (the public domain). Null when the
            publisher owns it.
        name_i18n (GetCharactersForASpecificTeammembersResponse200DataItemNameI18N): One name per language, keyed by BCP
            47 tag.
        aliases_i18n (GetCharactersForASpecificTeammembersResponse200DataItemAliasesI18N): Alternative names per
            language.
        original_locale (None | str): The language the entity is from, a BCP 47 tag.
        real_name_i18n (GetCharactersForASpecificTeammembersResponse200DataItemRealNameI18N): One name per language,
            keyed by BCP 47 tag.
        publisher_name (None | str | Unset): Present when the character has a publisher.
        pivot_role (str | Unset): Present when the membership has a role.
        pivot_joined_date (str | Unset): Present when the membership has a join date.
        pivot_left_date (str | Unset): Present when the membership has an end date.
    """

    id: int
    name: None | str
    slug: None | str
    real_name: None | str
    aliases: list[str]
    race: None | str
    image_url: None | str
    images: GetCharactersForASpecificTeammembersResponse200DataItemImagesType0 | None
    appearances_count: int
    is_real_person: bool
    rights_status: (
        GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType1
        | GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1
        | GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType3Type1
        | None
    )
    name_i18n: GetCharactersForASpecificTeammembersResponse200DataItemNameI18N
    aliases_i18n: GetCharactersForASpecificTeammembersResponse200DataItemAliasesI18N
    original_locale: None | str
    real_name_i18n: GetCharactersForASpecificTeammembersResponse200DataItemRealNameI18N
    publisher_name: None | str | Unset = UNSET
    pivot_role: str | Unset = UNSET
    pivot_joined_date: str | Unset = UNSET
    pivot_left_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_images_type_0 import (
            GetCharactersForASpecificTeammembersResponse200DataItemImagesType0,  # noqa: PLC0415
        )

        id = self.id

        name: None | str
        name = self.name

        slug: None | str
        slug = self.slug

        real_name: None | str
        real_name = self.real_name

        aliases = self.aliases

        race: None | str
        race = self.race

        image_url: None | str
        image_url = self.image_url

        images: dict[str, Any] | None
        if isinstance(self.images, GetCharactersForASpecificTeammembersResponse200DataItemImagesType0):
            images = self.images.to_dict()
        else:
            images = self.images

        appearances_count = self.appearances_count

        is_real_person = self.is_real_person

        rights_status: None | str
        if isinstance(self.rights_status, str):
            rights_status = self.rights_status
        elif isinstance(self.rights_status, str):
            rights_status = self.rights_status
        elif isinstance(self.rights_status, str):
            rights_status = self.rights_status
        else:
            rights_status = self.rights_status

        name_i18n = self.name_i18n.to_dict()

        aliases_i18n = self.aliases_i18n.to_dict()

        original_locale: None | str
        original_locale = self.original_locale

        real_name_i18n = self.real_name_i18n.to_dict()

        publisher_name: None | str | Unset
        if isinstance(self.publisher_name, Unset):
            publisher_name = UNSET
        else:
            publisher_name = self.publisher_name

        pivot_role = self.pivot_role

        pivot_joined_date = self.pivot_joined_date

        pivot_left_date = self.pivot_left_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "real_name": real_name,
                "aliases": aliases,
                "race": race,
                "image_url": image_url,
                "images": images,
                "appearances_count": appearances_count,
                "is_real_person": is_real_person,
                "rights_status": rights_status,
                "name_i18n": name_i18n,
                "aliases_i18n": aliases_i18n,
                "original_locale": original_locale,
                "real_name_i18n": real_name_i18n,
            }
        )
        if publisher_name is not UNSET:
            field_dict["publisher_name"] = publisher_name
        if pivot_role is not UNSET:
            field_dict["pivot_role"] = pivot_role
        if pivot_joined_date is not UNSET:
            field_dict["pivot_joined_date"] = pivot_joined_date
        if pivot_left_date is not UNSET:
            field_dict["pivot_left_date"] = pivot_left_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_aliases_i18n import (
            GetCharactersForASpecificTeammembersResponse200DataItemAliasesI18N,  # noqa: PLC0415
        )
        from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_images_type_0 import (
            GetCharactersForASpecificTeammembersResponse200DataItemImagesType0,  # noqa: PLC0415
        )
        from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_name_i18n import (
            GetCharactersForASpecificTeammembersResponse200DataItemNameI18N,  # noqa: PLC0415
        )
        from ..models.get_characters_for_a_specific_teammembers_response_200_data_item_real_name_i18n import (
            GetCharactersForASpecificTeammembersResponse200DataItemRealNameI18N,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_slug(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        slug = _parse_slug(d.pop("slug"))

        def _parse_real_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        real_name = _parse_real_name(d.pop("real_name"))

        aliases = cast(list[str], d.pop("aliases"))

        def _parse_race(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        race = _parse_race(d.pop("race"))

        def _parse_image_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        image_url = _parse_image_url(d.pop("image_url"))

        def _parse_images(data: object) -> GetCharactersForASpecificTeammembersResponse200DataItemImagesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                images_type_0 = GetCharactersForASpecificTeammembersResponse200DataItemImagesType0.from_dict(data)

                return images_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCharactersForASpecificTeammembersResponse200DataItemImagesType0 | None, data)

        images = _parse_images(d.pop("images"))

        appearances_count = d.pop("appearances_count")

        is_real_person = d.pop("is_real_person")

        def _parse_rights_status(
            data: object,
        ) -> (
            GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType1
            | GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1
            | GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rights_status_type_1 = (
                    check_get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_1(data)
                )

                return rights_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rights_status_type_2_type_1 = (
                    check_get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_2_type_1(
                        data
                    )
                )

                return rights_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rights_status_type_3_type_1 = (
                    check_get_characters_for_a_specific_teammembers_response_200_data_item_rights_status_type_3_type_1(
                        data
                    )
                )

                return rights_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType1
                | GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType2Type1
                | GetCharactersForASpecificTeammembersResponse200DataItemRightsStatusType3Type1
                | None,
                data,
            )

        rights_status = _parse_rights_status(d.pop("rights_status"))

        name_i18n = GetCharactersForASpecificTeammembersResponse200DataItemNameI18N.from_dict(d.pop("name_i18n"))

        aliases_i18n = GetCharactersForASpecificTeammembersResponse200DataItemAliasesI18N.from_dict(
            d.pop("aliases_i18n")
        )

        def _parse_original_locale(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original_locale = _parse_original_locale(d.pop("original_locale"))

        real_name_i18n = GetCharactersForASpecificTeammembersResponse200DataItemRealNameI18N.from_dict(
            d.pop("real_name_i18n")
        )

        def _parse_publisher_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        publisher_name = _parse_publisher_name(d.pop("publisher_name", UNSET))

        pivot_role = d.pop("pivot_role", UNSET)

        pivot_joined_date = d.pop("pivot_joined_date", UNSET)

        pivot_left_date = d.pop("pivot_left_date", UNSET)

        get_characters_for_a_specific_teammembers_response_200_data_item = cls(
            id=id,
            name=name,
            slug=slug,
            real_name=real_name,
            aliases=aliases,
            race=race,
            image_url=image_url,
            images=images,
            appearances_count=appearances_count,
            is_real_person=is_real_person,
            rights_status=rights_status,
            name_i18n=name_i18n,
            aliases_i18n=aliases_i18n,
            original_locale=original_locale,
            real_name_i18n=real_name_i18n,
            publisher_name=publisher_name,
            pivot_role=pivot_role,
            pivot_joined_date=pivot_joined_date,
            pivot_left_date=pivot_left_date,
        )

        get_characters_for_a_specific_teammembers_response_200_data_item.additional_properties = d
        return get_characters_for_a_specific_teammembers_response_200_data_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
