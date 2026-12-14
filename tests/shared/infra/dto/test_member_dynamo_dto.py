from src.shared.domain.entities.member import Member
from src.shared.infra.dto.member_dynamo_dto import MemberDynamoDTO
from src.shared.infra.external.dynamo.dynamo_keys import EntityKind, PK_ATTR, SK_ATTR


def test_from_entity_to_dynamo():
    member = Member(
        member_id="f4019bd7-52d3-463d-8ab1-1d373c004a43",
        member_photo="https://teiacriativa.com/assets/alice.jpg",
        member_name="Alice Silva",
        member_intro="Desenvolvedora Backend",
    )

    data = MemberDynamoDTO.from_entity_to_dynamo(member)

    assert data[PK_ATTR] == EntityKind.MEMBER.value
    assert data[SK_ATTR] == f"MEMBER#{member.member_id}"
    assert data["member_id"] == str(member.member_id)
    assert data["member_photo"] == str(member.member_photo)


def test_from_dynamo_to_entity_roundtrip():
    member = Member(
        member_id="f4019bd7-52d3-463d-8ab1-1d373c004a43",
        member_photo="https://teiacriativa.com/assets/alice.jpg",
        member_name="Alice Silva",
        member_intro="Desenvolvedora Backend",
    )

    entity = MemberDynamoDTO.from_dynamo_to_entity(
        MemberDynamoDTO.from_entity_to_dynamo(member)
    )

    assert entity == member
