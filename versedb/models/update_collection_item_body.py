from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_collection_item_body_custom_fields_item import UpdateCollectionItemBodyCustomFieldsItem


T = TypeVar("T", bound="UpdateCollectionItemBody")


@_attrs_define
class UpdateCollectionItemBody:
    """
    Attributes:
        variant_id (int | None | Unset): The catalog variant the copy is of. Must be a live variant of the issue. A copy
            with a `variant_id` is always saved with `is_variant: true`, whatever `is_variant` the request sends. On an
            update, leave it out to keep the copy on its variant; `null` unlinks the copy, which then keeps `is_variant`
            only if it has a `variant_description` or a `variant_type` other than `standard`, unless the same request sends
            `is_variant`.
        condition (None | str | Unset): Comic condition grade (CGC scale). One of: `MT`, `NM/MT`, `NM+`, `NM`, `NM-`,
            `VF/NM`, `VF+`, `VF`, `VF-`, `F/VF`, `F+`, `F`, `F-`, `VG/F`, `VG+`, `VG`, `VG-`, `G/VG`, `G`, `FR`, `PR`.
        notes (None | str | Unset): User notes about this copy. Must not be greater than 5000 characters.
        price_paid (float | None | Unset): Purchase price in dollars. Must be at least 0. Must not be greater than
            999999.99.
        format_ (None | str | Unset): Physical format of the copy. One of: `standard`, `trade_paperback`, `hardcover`,
            `omnibus`, `deluxe_edition`, `annual`, `graphic_novel`, `digital`, `treasury`, `magazine`, `prestige`, `digest`,
            `other`. A copy added without one is saved as `digital` when its issue is sold only digitally or its cover is a
            digital edition.
        purchase_source (None | str | Unset): Where the comic was purchased. One of: `comic_shop`, `online_retailer`,
            `auction`, `convention`, `private_seller`, `subscription`, `digital_platform`, `second_hand_store`,
            `inheritance`, `gift`, `trade`, `other`.
        purchase_store (None | str | Unset): Name of the store the copy was bought from, as free text. Use comic_shop_id
            instead where the shop is one VerseDB catalogs. Must not be greater than 255 characters.
        custom_label (None | str | Unset): The collector's own label for this copy. Free-text and unrelated to a slab
            label. Must not be greater than 255 characters.
        bagged_at (None | str | Unset): Date the copy was bagged and boarded (YYYY-MM-DD). Must be a valid date.
        personal_rating (float | None | Unset): The collector's own rating of this copy, in half stars from 0.5 to 5.
            Private to the copy: it is not a review and feeds no community average. One of: 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4,
            4.5, 5.
        tags (list[str] | Unset): The collector's own labels for this copy. Private to the account — one user's tags are
            never visible to another. At most 20 tags, each at most 100 characters.
        comic_shop_id (int | None | Unset): ID of the specific comic shop the copy was purchased from. Self-reported;
            independent of purchase_source. Must match an existing stored value.
        acquisition_method (None | str | Unset): How the comic was acquired. One of: `purchase`, `trade`, `gift`,
            `inheritance`, `subscription`, `found`, `other`.
        purchased_at (None | str | Unset): Date of purchase (YYYY-MM-DD). Must be a valid date.
        storage_location (None | str | Unset): Where the comic is stored. Must not be greater than 255 characters.
        belongs_to (None | str | Unset): Whose book this copy is, such as someone in your household. A name you type; it
            links to no account and only you see it. Must not be greater than 255 characters.
        is_signed (bool | Unset): Whether the comic is signed.
        signed_by (None | str | Unset): Name(s) of the creator(s) who signed the comic. Free-text. Comma-separate
            multiple signers. Must not be greater than 255 characters.
        is_variant (bool | Unset): Whether this copy is a variant cover. Ignored for a copy with a `variant_id`, which
            is always a variant. On an update that sends `variant_id: null`, this is the value the unlinked copy takes.
        variant_description (None | str | Unset): Free-text description of the variant cover. Must not be greater than
            500 characters.
        variant_type (None | str | Unset): Variant classification (standard, cover_variant, retailer_exclusive,
            incentive_variant, ratio_variant, virgin_variant, etc.). One of: `standard`, `cover_variant`,
            `retailer_exclusive`, `convention_exclusive`, `incentive_variant`, `ratio_variant`, `foil_variant`,
            `sketch_variant`, `virgin_variant`, `blank_variant`, `artist_variant`, `hologram_variant`,
            `glow_in_dark_variant`, `facsimile`, `reprint`, `digital`, `other`.
        graded (bool | Unset): Whether the comic is professionally graded.
        grade_score (None | str | Unset): Numeric grade score (e.g. 9.8). Must not be greater than 10 characters.
        grading_company (None | str | Unset): Grading company (CGC, CBCS, PSA, PGX, other, self_graded). One of: `CGC`,
            `CBCS`, `PSA`, `PGX`, `other`, `self_graded`.
        grading_number (None | str | Unset): Grading certification number. Must not be greater than 50 characters.
        label_type (None | str | Unset): Slab label tier (e.g. universal, signature_series, restored, qualified). One
            of: `universal`, `signature_series`, `qualified`, `restored`, `cgcxjsa`, `standard`, `verified_signature`,
            `signed`, `conserved`, `pedigree`.
        page_quality (None | str | Unset): Interior page color quality from the slab label. One of: `white`,
            `off_white_to_white`, `off_white`, `cream_to_off_white`, `light_tan`, `tan`, `brittle`.
        grader_notes (None | str | Unset): Free-text notes printed on the slab label. Must not be greater than 2000
            characters.
        print_number (None | str | Unset): Which print this copy is (1st, 2nd, 3rd, … or other). One of: `1st`, `2nd`,
            `3rd`, `4th`, `5th`, `6th`, `7th`, `8th`, `9th`, `10th`, `other`.
        signature_witness (None | str | Unset): Authentication of the signature (CGC, CBCS, JSA, PSA/DNA,
            witnessed_in_person, unwitnessed, other). One of: `CGC`, `CBCS`, `JSA`, `PSA/DNA`, `witnessed_in_person`,
            `unwitnessed`, `other`.
        estimated_value (float | None | Unset): Current estimated value in dollars. Must be at least 0. Must not be
            greater than 999999.99.
        for_sale (bool | Unset): Whether the item is for sale.
        status (str | Unset): Whether the copy is owned, for_sale, or sold. A sold copy keeps its record but leaves the
            collection totals. One of: `owned`, `for_sale`, `sold`.
        sold_at (None | str | Unset): Date the copy was sold. Must be a valid date.
        price_sold (float | None | Unset): What the copy sold for, in dollars. Must be at least 0. Must not be greater
            than 99999999.99.
        for_trade (bool | Unset): Whether the item is available for trade.
        is_read (bool | Unset): Whether the issue has been read.
        read_at (None | str | Unset): When the issue was read (YYYY-MM-DD). Cannot be in the future. Must be a valid
            date. Must be a date before or equal to <code>today</code>.
        read_undated (bool | Unset): True to clear the date of the issue's read and keep it read. Cannot be sent with
            `read_at`.
        custom_fields (list[UpdateCollectionItemBodyCustomFieldsItem] | Unset): Values for the user's own custom fields,
            read from the body alone. Unlike `tags`, these merge: a field left out keeps its value, and `null` or blank text
            clears it. Any other key in an entry is ignored. Setting a value needs PRO; clearing one, or sending back the
            value the copy holds, does not. A refused entry is a 422 on `custom_fields.N.id` (not one of the user's fields,
            or listed twice) or `custom_fields.N.value` (no `value`, or one that does not fit the field's type), N being its
            place in the list from 0.
    """

    variant_id: int | None | Unset = UNSET
    condition: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    price_paid: float | None | Unset = UNSET
    format_: None | str | Unset = UNSET
    purchase_source: None | str | Unset = UNSET
    purchase_store: None | str | Unset = UNSET
    custom_label: None | str | Unset = UNSET
    bagged_at: None | str | Unset = UNSET
    personal_rating: float | None | Unset = UNSET
    tags: list[str] | Unset = UNSET
    comic_shop_id: int | None | Unset = UNSET
    acquisition_method: None | str | Unset = UNSET
    purchased_at: None | str | Unset = UNSET
    storage_location: None | str | Unset = UNSET
    belongs_to: None | str | Unset = UNSET
    is_signed: bool | Unset = UNSET
    signed_by: None | str | Unset = UNSET
    is_variant: bool | Unset = UNSET
    variant_description: None | str | Unset = UNSET
    variant_type: None | str | Unset = UNSET
    graded: bool | Unset = UNSET
    grade_score: None | str | Unset = UNSET
    grading_company: None | str | Unset = UNSET
    grading_number: None | str | Unset = UNSET
    label_type: None | str | Unset = UNSET
    page_quality: None | str | Unset = UNSET
    grader_notes: None | str | Unset = UNSET
    print_number: None | str | Unset = UNSET
    signature_witness: None | str | Unset = UNSET
    estimated_value: float | None | Unset = UNSET
    for_sale: bool | Unset = UNSET
    status: str | Unset = UNSET
    sold_at: None | str | Unset = UNSET
    price_sold: float | None | Unset = UNSET
    for_trade: bool | Unset = UNSET
    is_read: bool | Unset = UNSET
    read_at: None | str | Unset = UNSET
    read_undated: bool | Unset = UNSET
    custom_fields: list[UpdateCollectionItemBodyCustomFieldsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        variant_id: int | None | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        else:
            variant_id = self.variant_id

        condition: None | str | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        else:
            condition = self.condition

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        price_paid: float | None | Unset
        if isinstance(self.price_paid, Unset):
            price_paid = UNSET
        else:
            price_paid = self.price_paid

        format_: None | str | Unset
        if isinstance(self.format_, Unset):
            format_ = UNSET
        else:
            format_ = self.format_

        purchase_source: None | str | Unset
        if isinstance(self.purchase_source, Unset):
            purchase_source = UNSET
        else:
            purchase_source = self.purchase_source

        purchase_store: None | str | Unset
        if isinstance(self.purchase_store, Unset):
            purchase_store = UNSET
        else:
            purchase_store = self.purchase_store

        custom_label: None | str | Unset
        if isinstance(self.custom_label, Unset):
            custom_label = UNSET
        else:
            custom_label = self.custom_label

        bagged_at: None | str | Unset
        if isinstance(self.bagged_at, Unset):
            bagged_at = UNSET
        else:
            bagged_at = self.bagged_at

        personal_rating: float | None | Unset
        if isinstance(self.personal_rating, Unset):
            personal_rating = UNSET
        else:
            personal_rating = self.personal_rating

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        comic_shop_id: int | None | Unset
        if isinstance(self.comic_shop_id, Unset):
            comic_shop_id = UNSET
        else:
            comic_shop_id = self.comic_shop_id

        acquisition_method: None | str | Unset
        if isinstance(self.acquisition_method, Unset):
            acquisition_method = UNSET
        else:
            acquisition_method = self.acquisition_method

        purchased_at: None | str | Unset
        if isinstance(self.purchased_at, Unset):
            purchased_at = UNSET
        else:
            purchased_at = self.purchased_at

        storage_location: None | str | Unset
        if isinstance(self.storage_location, Unset):
            storage_location = UNSET
        else:
            storage_location = self.storage_location

        belongs_to: None | str | Unset
        if isinstance(self.belongs_to, Unset):
            belongs_to = UNSET
        else:
            belongs_to = self.belongs_to

        is_signed = self.is_signed

        signed_by: None | str | Unset
        if isinstance(self.signed_by, Unset):
            signed_by = UNSET
        else:
            signed_by = self.signed_by

        is_variant = self.is_variant

        variant_description: None | str | Unset
        if isinstance(self.variant_description, Unset):
            variant_description = UNSET
        else:
            variant_description = self.variant_description

        variant_type: None | str | Unset
        if isinstance(self.variant_type, Unset):
            variant_type = UNSET
        else:
            variant_type = self.variant_type

        graded = self.graded

        grade_score: None | str | Unset
        if isinstance(self.grade_score, Unset):
            grade_score = UNSET
        else:
            grade_score = self.grade_score

        grading_company: None | str | Unset
        if isinstance(self.grading_company, Unset):
            grading_company = UNSET
        else:
            grading_company = self.grading_company

        grading_number: None | str | Unset
        if isinstance(self.grading_number, Unset):
            grading_number = UNSET
        else:
            grading_number = self.grading_number

        label_type: None | str | Unset
        if isinstance(self.label_type, Unset):
            label_type = UNSET
        else:
            label_type = self.label_type

        page_quality: None | str | Unset
        if isinstance(self.page_quality, Unset):
            page_quality = UNSET
        else:
            page_quality = self.page_quality

        grader_notes: None | str | Unset
        if isinstance(self.grader_notes, Unset):
            grader_notes = UNSET
        else:
            grader_notes = self.grader_notes

        print_number: None | str | Unset
        if isinstance(self.print_number, Unset):
            print_number = UNSET
        else:
            print_number = self.print_number

        signature_witness: None | str | Unset
        if isinstance(self.signature_witness, Unset):
            signature_witness = UNSET
        else:
            signature_witness = self.signature_witness

        estimated_value: float | None | Unset
        if isinstance(self.estimated_value, Unset):
            estimated_value = UNSET
        else:
            estimated_value = self.estimated_value

        for_sale = self.for_sale

        status = self.status

        sold_at: None | str | Unset
        if isinstance(self.sold_at, Unset):
            sold_at = UNSET
        else:
            sold_at = self.sold_at

        price_sold: float | None | Unset
        if isinstance(self.price_sold, Unset):
            price_sold = UNSET
        else:
            price_sold = self.price_sold

        for_trade = self.for_trade

        is_read = self.is_read

        read_at: None | str | Unset
        if isinstance(self.read_at, Unset):
            read_at = UNSET
        else:
            read_at = self.read_at

        read_undated = self.read_undated

        custom_fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = []
            for custom_fields_item_data in self.custom_fields:
                custom_fields_item = custom_fields_item_data.to_dict()
                custom_fields.append(custom_fields_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if variant_id is not UNSET:
            field_dict["variant_id"] = variant_id
        if condition is not UNSET:
            field_dict["condition"] = condition
        if notes is not UNSET:
            field_dict["notes"] = notes
        if price_paid is not UNSET:
            field_dict["price_paid"] = price_paid
        if format_ is not UNSET:
            field_dict["format"] = format_
        if purchase_source is not UNSET:
            field_dict["purchase_source"] = purchase_source
        if purchase_store is not UNSET:
            field_dict["purchase_store"] = purchase_store
        if custom_label is not UNSET:
            field_dict["custom_label"] = custom_label
        if bagged_at is not UNSET:
            field_dict["bagged_at"] = bagged_at
        if personal_rating is not UNSET:
            field_dict["personal_rating"] = personal_rating
        if tags is not UNSET:
            field_dict["tags"] = tags
        if comic_shop_id is not UNSET:
            field_dict["comic_shop_id"] = comic_shop_id
        if acquisition_method is not UNSET:
            field_dict["acquisition_method"] = acquisition_method
        if purchased_at is not UNSET:
            field_dict["purchased_at"] = purchased_at
        if storage_location is not UNSET:
            field_dict["storage_location"] = storage_location
        if belongs_to is not UNSET:
            field_dict["belongs_to"] = belongs_to
        if is_signed is not UNSET:
            field_dict["is_signed"] = is_signed
        if signed_by is not UNSET:
            field_dict["signed_by"] = signed_by
        if is_variant is not UNSET:
            field_dict["is_variant"] = is_variant
        if variant_description is not UNSET:
            field_dict["variant_description"] = variant_description
        if variant_type is not UNSET:
            field_dict["variant_type"] = variant_type
        if graded is not UNSET:
            field_dict["graded"] = graded
        if grade_score is not UNSET:
            field_dict["grade_score"] = grade_score
        if grading_company is not UNSET:
            field_dict["grading_company"] = grading_company
        if grading_number is not UNSET:
            field_dict["grading_number"] = grading_number
        if label_type is not UNSET:
            field_dict["label_type"] = label_type
        if page_quality is not UNSET:
            field_dict["page_quality"] = page_quality
        if grader_notes is not UNSET:
            field_dict["grader_notes"] = grader_notes
        if print_number is not UNSET:
            field_dict["print_number"] = print_number
        if signature_witness is not UNSET:
            field_dict["signature_witness"] = signature_witness
        if estimated_value is not UNSET:
            field_dict["estimated_value"] = estimated_value
        if for_sale is not UNSET:
            field_dict["for_sale"] = for_sale
        if status is not UNSET:
            field_dict["status"] = status
        if sold_at is not UNSET:
            field_dict["sold_at"] = sold_at
        if price_sold is not UNSET:
            field_dict["price_sold"] = price_sold
        if for_trade is not UNSET:
            field_dict["for_trade"] = for_trade
        if is_read is not UNSET:
            field_dict["is_read"] = is_read
        if read_at is not UNSET:
            field_dict["read_at"] = read_at
        if read_undated is not UNSET:
            field_dict["read_undated"] = read_undated
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_collection_item_body_custom_fields_item import UpdateCollectionItemBodyCustomFieldsItem  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_variant_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        variant_id = _parse_variant_id(d.pop("variant_id", UNSET))

        def _parse_condition(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        def _parse_price_paid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_paid = _parse_price_paid(d.pop("price_paid", UNSET))

        def _parse_format_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        format_ = _parse_format_(d.pop("format", UNSET))

        def _parse_purchase_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchase_source = _parse_purchase_source(d.pop("purchase_source", UNSET))

        def _parse_purchase_store(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchase_store = _parse_purchase_store(d.pop("purchase_store", UNSET))

        def _parse_custom_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_label = _parse_custom_label(d.pop("custom_label", UNSET))

        def _parse_bagged_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bagged_at = _parse_bagged_at(d.pop("bagged_at", UNSET))

        def _parse_personal_rating(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        personal_rating = _parse_personal_rating(d.pop("personal_rating", UNSET))

        tags = cast(list[str], d.pop("tags", UNSET))

        def _parse_comic_shop_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        comic_shop_id = _parse_comic_shop_id(d.pop("comic_shop_id", UNSET))

        def _parse_acquisition_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acquisition_method = _parse_acquisition_method(d.pop("acquisition_method", UNSET))

        def _parse_purchased_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchased_at = _parse_purchased_at(d.pop("purchased_at", UNSET))

        def _parse_storage_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        storage_location = _parse_storage_location(d.pop("storage_location", UNSET))

        def _parse_belongs_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        belongs_to = _parse_belongs_to(d.pop("belongs_to", UNSET))

        is_signed = d.pop("is_signed", UNSET)

        def _parse_signed_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_by = _parse_signed_by(d.pop("signed_by", UNSET))

        is_variant = d.pop("is_variant", UNSET)

        def _parse_variant_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_description = _parse_variant_description(d.pop("variant_description", UNSET))

        def _parse_variant_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variant_type = _parse_variant_type(d.pop("variant_type", UNSET))

        graded = d.pop("graded", UNSET)

        def _parse_grade_score(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grade_score = _parse_grade_score(d.pop("grade_score", UNSET))

        def _parse_grading_company(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grading_company = _parse_grading_company(d.pop("grading_company", UNSET))

        def _parse_grading_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grading_number = _parse_grading_number(d.pop("grading_number", UNSET))

        def _parse_label_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_type = _parse_label_type(d.pop("label_type", UNSET))

        def _parse_page_quality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        page_quality = _parse_page_quality(d.pop("page_quality", UNSET))

        def _parse_grader_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grader_notes = _parse_grader_notes(d.pop("grader_notes", UNSET))

        def _parse_print_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        print_number = _parse_print_number(d.pop("print_number", UNSET))

        def _parse_signature_witness(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signature_witness = _parse_signature_witness(d.pop("signature_witness", UNSET))

        def _parse_estimated_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimated_value = _parse_estimated_value(d.pop("estimated_value", UNSET))

        for_sale = d.pop("for_sale", UNSET)

        status = d.pop("status", UNSET)

        def _parse_sold_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sold_at = _parse_sold_at(d.pop("sold_at", UNSET))

        def _parse_price_sold(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_sold = _parse_price_sold(d.pop("price_sold", UNSET))

        for_trade = d.pop("for_trade", UNSET)

        is_read = d.pop("is_read", UNSET)

        def _parse_read_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        read_at = _parse_read_at(d.pop("read_at", UNSET))

        read_undated = d.pop("read_undated", UNSET)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: list[UpdateCollectionItemBodyCustomFieldsItem] | Unset = UNSET
        if _custom_fields is not UNSET:
            custom_fields = []
            for custom_fields_item_data in _custom_fields:
                custom_fields_item = UpdateCollectionItemBodyCustomFieldsItem.from_dict(custom_fields_item_data)

                custom_fields.append(custom_fields_item)

        update_collection_item_body = cls(
            variant_id=variant_id,
            condition=condition,
            notes=notes,
            price_paid=price_paid,
            format_=format_,
            purchase_source=purchase_source,
            purchase_store=purchase_store,
            custom_label=custom_label,
            bagged_at=bagged_at,
            personal_rating=personal_rating,
            tags=tags,
            comic_shop_id=comic_shop_id,
            acquisition_method=acquisition_method,
            purchased_at=purchased_at,
            storage_location=storage_location,
            belongs_to=belongs_to,
            is_signed=is_signed,
            signed_by=signed_by,
            is_variant=is_variant,
            variant_description=variant_description,
            variant_type=variant_type,
            graded=graded,
            grade_score=grade_score,
            grading_company=grading_company,
            grading_number=grading_number,
            label_type=label_type,
            page_quality=page_quality,
            grader_notes=grader_notes,
            print_number=print_number,
            signature_witness=signature_witness,
            estimated_value=estimated_value,
            for_sale=for_sale,
            status=status,
            sold_at=sold_at,
            price_sold=price_sold,
            for_trade=for_trade,
            is_read=is_read,
            read_at=read_at,
            read_undated=read_undated,
            custom_fields=custom_fields,
        )

        update_collection_item_body.additional_properties = d
        return update_collection_item_body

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
