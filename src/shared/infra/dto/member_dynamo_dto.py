from src.shared.domain.entities.member import Member
from src.shared.infra.external.dynamo.dynamo_keys import (
    EntityKind,
    PK_ATTR,
    SK_ATTR,
    partition_key,
    sort_key,
    strip_keys,
)


class MemberDynamoDTO:
    @staticmethod
    def from_entity_to_dynamo(member: Member) -> dict:
        return {
            PK_ATTR: partition_key(kind=EntityKind.MEMBER),
            SK_ATTR: sort_key(id=member.member_id, kind=EntityKind.MEMBER),
            "member_id": str(member.member_id),
            "member_photo": str(member.member_photo),
            "member_name": member.member_name,
            "member_intro": member.member_intro,
        }

    @staticmethod
    def from_dynamo_to_entity(member_data: dict) -> Member:
        return Member.model_validate(obj=strip_keys(member_data))
