from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_issue_variants_response_200_data_item_comic_events_item import (
        GetIssueVariantsResponse200DataItemComicEventsItem,
    )
    from ..models.get_issue_variants_response_200_data_item_creators_item import (
        GetIssueVariantsResponse200DataItemCreatorsItem,
    )
    from ..models.get_issue_variants_response_200_data_item_images_type_0 import (
        GetIssueVariantsResponse200DataItemImagesType0,
    )
    from ..models.get_issue_variants_response_200_data_item_shops_item import (
        GetIssueVariantsResponse200DataItemShopsItem,
    )
    from ..models.get_issue_variants_response_200_data_item_variant_name_i18n import (
        GetIssueVariantsResponse200DataItemVariantNameI18N,
    )


T = TypeVar("T", bound="GetIssueVariantsResponse200DataItem")


@_attrs_define
class GetIssueVariantsResponse200DataItem:
    """
    Attributes:
        id (int):
        issue_id (int | None):
        variant_name (None | str):
        cover_url (None | str):
        images (GetIssueVariantsResponse200DataItemImagesType0 | None):
        variant_type (None | str):
        ratio (None | str):
        price (None | str):
        currency_code (None | str):
        formatted_price (None | str):
        ean (None | str):
        release_date (None | str): This edition's own on-sale date (YYYY-MM-DD), for a later printing or an exclusive
            that ships apart from its issue. Null when it ships with the issue: use the issue's release_date.
        print_run (int | None): How many copies of this cover were printed. Null when no source states it.
        cover_letter (None | str): The letter the cover is listed under, one to three capitals (A, B, AA). Null where
            covers are not lettered.
        is_nsfw (bool):
        creators (list[GetIssueVariantsResponse200DataItemCreatorsItem]):
        variant_name_i18n (GetIssueVariantsResponse200DataItemVariantNameI18N): One name per language, keyed by BCP 47
            tag.
        upc (None | str): This cover's UPC barcode, with its add-on digits.
        isbn (None | str): This edition's ISBN-13.
        sku (None | str): The publisher's or distributor's SKU for this cover.
        lunar_code (None | str): Lunar Distribution's order code.
        universal_code (None | str): Universal Distribution's order code.
        diamond_code (None | str): Diamond Comic Distributors' order code.
        printing (int | None): Which printing this edition is (2 for a second printing). Null when no source states it.
        comic_events (list[GetIssueVariantsResponse200DataItemComicEventsItem]): The conventions this cover was made
            for, such as a convention exclusive.
        shops (list[GetIssueVariantsResponse200DataItemShopsItem] | Unset): The comic shops a retailer exclusive was
            made for, in display order. On the variants list and the variant page.
    """

    id: int
    issue_id: int | None
    variant_name: None | str
    cover_url: None | str
    images: GetIssueVariantsResponse200DataItemImagesType0 | None
    variant_type: None | str
    ratio: None | str
    price: None | str
    currency_code: None | str
    formatted_price: None | str
    ean: None | str
    release_date: None | str
    print_run: int | None
    cover_letter: None | str
    is_nsfw: bool
    creators: list[GetIssueVariantsResponse200DataItemCreatorsItem]
    variant_name_i18n: GetIssueVariantsResponse200DataItemVariantNameI18N
    upc: None | str
    isbn: None | str
    sku: None | str
    lunar_code: None | str
    universal_code: None | str
    diamond_code: None | str
    printing: int | None
    comic_events: list[GetIssueVariantsResponse200DataItemComicEventsItem]
    shops: list[GetIssueVariantsResponse200DataItemShopsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_issue_variants_response_200_data_item_images_type_0 import (
            GetIssueVariantsResponse200DataItemImagesType0,  # noqa: PLC0415
        )

        id = self.id

        issue_id: int | None
        issue_id = self.issue_id

        variant_name: None | str
        variant_name = self.variant_name

        cover_url: None | str
        cover_url = self.cover_url

        images: dict[str, Any] | None
        if isinstance(self.images, GetIssueVariantsResponse200DataItemImagesType0):
            images = self.images.to_dict()
        else:
            images = self.images

        variant_type: None | str
        variant_type = self.variant_type

        ratio: None | str
        ratio = self.ratio

        price: None | str
        price = self.price

        currency_code: None | str
        currency_code = self.currency_code

        formatted_price: None | str
        formatted_price = self.formatted_price

        ean: None | str
        ean = self.ean

        release_date: None | str
        release_date = self.release_date

        print_run: int | None
        print_run = self.print_run

        cover_letter: None | str
        cover_letter = self.cover_letter

        is_nsfw = self.is_nsfw

        creators = []
        for creators_item_data in self.creators:
            creators_item = creators_item_data.to_dict()
            creators.append(creators_item)

        variant_name_i18n = self.variant_name_i18n.to_dict()

        upc: None | str
        upc = self.upc

        isbn: None | str
        isbn = self.isbn

        sku: None | str
        sku = self.sku

        lunar_code: None | str
        lunar_code = self.lunar_code

        universal_code: None | str
        universal_code = self.universal_code

        diamond_code: None | str
        diamond_code = self.diamond_code

        printing: int | None
        printing = self.printing

        comic_events = []
        for comic_events_item_data in self.comic_events:
            comic_events_item = comic_events_item_data.to_dict()
            comic_events.append(comic_events_item)

        shops: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.shops, Unset):
            shops = []
            for shops_item_data in self.shops:
                shops_item = shops_item_data.to_dict()
                shops.append(shops_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "issue_id": issue_id,
                "variant_name": variant_name,
                "cover_url": cover_url,
                "images": images,
                "variant_type": variant_type,
                "ratio": ratio,
                "price": price,
                "currency_code": currency_code,
                "formatted_price": formatted_price,
                "ean": ean,
                "release_date": release_date,
                "print_run": print_run,
                "cover_letter": cover_letter,
                "is_nsfw": is_nsfw,
                "creators": creators,
                "variant_name_i18n": variant_name_i18n,
                "upc": upc,
                "isbn": isbn,
                "sku": sku,
                "lunar_code": lunar_code,
                "universal_code": universal_code,
                "diamond_code": diamond_code,
                "printing": printing,
                "comic_events": comic_events,
            }
        )
        if shops is not UNSET:
            field_dict["shops"] = shops

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_issue_variants_response_200_data_item_comic_events_item import (
            GetIssueVariantsResponse200DataItemComicEventsItem,  # noqa: PLC0415
        )
        from ..models.get_issue_variants_response_200_data_item_creators_item import (
            GetIssueVariantsResponse200DataItemCreatorsItem,  # noqa: PLC0415
        )
        from ..models.get_issue_variants_response_200_data_item_images_type_0 import (
            GetIssueVariantsResponse200DataItemImagesType0,  # noqa: PLC0415
        )
        from ..models.get_issue_variants_response_200_data_item_shops_item import (
            GetIssueVariantsResponse200DataItemShopsItem,  # noqa: PLC0415
        )
        from ..models.get_issue_variants_response_200_data_item_variant_name_i18n import (
            GetIssueVariantsResponse200DataItemVariantNameI18N,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_issue_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        issue_id = _parse_issue_id(d.pop("issue_id"))

        def _parse_variant_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        variant_name = _parse_variant_name(d.pop("variant_name"))

        def _parse_cover_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cover_url = _parse_cover_url(d.pop("cover_url"))

        def _parse_images(data: object) -> GetIssueVariantsResponse200DataItemImagesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                images_type_0 = GetIssueVariantsResponse200DataItemImagesType0.from_dict(data)

                return images_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetIssueVariantsResponse200DataItemImagesType0 | None, data)

        images = _parse_images(d.pop("images"))

        def _parse_variant_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        variant_type = _parse_variant_type(d.pop("variant_type"))

        def _parse_ratio(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ratio = _parse_ratio(d.pop("ratio"))

        def _parse_price(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        price = _parse_price(d.pop("price"))

        def _parse_currency_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency_code = _parse_currency_code(d.pop("currency_code"))

        def _parse_formatted_price(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        formatted_price = _parse_formatted_price(d.pop("formatted_price"))

        def _parse_ean(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ean = _parse_ean(d.pop("ean"))

        def _parse_release_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        release_date = _parse_release_date(d.pop("release_date"))

        def _parse_print_run(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        print_run = _parse_print_run(d.pop("print_run"))

        def _parse_cover_letter(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cover_letter = _parse_cover_letter(d.pop("cover_letter"))

        is_nsfw = d.pop("is_nsfw")

        creators = []
        _creators = d.pop("creators")
        for creators_item_data in _creators:
            creators_item = GetIssueVariantsResponse200DataItemCreatorsItem.from_dict(creators_item_data)

            creators.append(creators_item)

        variant_name_i18n = GetIssueVariantsResponse200DataItemVariantNameI18N.from_dict(d.pop("variant_name_i18n"))

        def _parse_upc(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        upc = _parse_upc(d.pop("upc"))

        def _parse_isbn(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        isbn = _parse_isbn(d.pop("isbn"))

        def _parse_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sku = _parse_sku(d.pop("sku"))

        def _parse_lunar_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        lunar_code = _parse_lunar_code(d.pop("lunar_code"))

        def _parse_universal_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        universal_code = _parse_universal_code(d.pop("universal_code"))

        def _parse_diamond_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        diamond_code = _parse_diamond_code(d.pop("diamond_code"))

        def _parse_printing(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        printing = _parse_printing(d.pop("printing"))

        comic_events = []
        _comic_events = d.pop("comic_events")
        for comic_events_item_data in _comic_events:
            comic_events_item = GetIssueVariantsResponse200DataItemComicEventsItem.from_dict(comic_events_item_data)

            comic_events.append(comic_events_item)

        _shops = d.pop("shops", UNSET)
        shops: list[GetIssueVariantsResponse200DataItemShopsItem] | Unset = UNSET
        if _shops is not UNSET:
            shops = []
            for shops_item_data in _shops:
                shops_item = GetIssueVariantsResponse200DataItemShopsItem.from_dict(shops_item_data)

                shops.append(shops_item)

        get_issue_variants_response_200_data_item = cls(
            id=id,
            issue_id=issue_id,
            variant_name=variant_name,
            cover_url=cover_url,
            images=images,
            variant_type=variant_type,
            ratio=ratio,
            price=price,
            currency_code=currency_code,
            formatted_price=formatted_price,
            ean=ean,
            release_date=release_date,
            print_run=print_run,
            cover_letter=cover_letter,
            is_nsfw=is_nsfw,
            creators=creators,
            variant_name_i18n=variant_name_i18n,
            upc=upc,
            isbn=isbn,
            sku=sku,
            lunar_code=lunar_code,
            universal_code=universal_code,
            diamond_code=diamond_code,
            printing=printing,
            comic_events=comic_events,
            shops=shops,
        )

        get_issue_variants_response_200_data_item.additional_properties = d
        return get_issue_variants_response_200_data_item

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
