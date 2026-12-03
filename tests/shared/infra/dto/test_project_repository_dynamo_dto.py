import uuid

from src.shared.domain.entities.project import Project
from src.shared.infra.dto.project_dynamo_dto import ProjectDynamoDTO
from src.shared.infra.external.dynamo.dynamo_keys import PK_ATTR, SK_ATTR


class Test_ProjectDynamoDTO:

    def _make_project(self) -> Project:
        return Project(
            title="Projeto Teste",
            description="Descrição do projeto de teste",
            associates=[uuid.uuid4()],
            display_image="https://exemplo.com/img.png",
            id=uuid.uuid4(),
        )

    def test_from_entity_to_dynamo(self):
        project = self._make_project()

        item = ProjectDynamoDTO.from_entity_to_dynamo(project)

        assert item[PK_ATTR] == "PROJECT"
        assert item[SK_ATTR] == f"PROJECT#{project.id}"
        assert item["id"] == str(project.id)
        assert item["title"] == project.title
        assert item["description"] == project.description
        assert item["associates"] == [str(a) for a in project.associates]
        assert item["display_image"] == project.display_image

    def test_from_dynamo_to_entity(self):
        project = self._make_project()
        item = ProjectDynamoDTO.from_entity_to_dynamo(project)

        entity = ProjectDynamoDTO.from_dynamo_to_entity(item)

        assert entity == project