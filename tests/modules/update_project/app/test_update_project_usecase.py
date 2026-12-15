import uuid
import pytest
from src.modules.update_project.app.update_project_usecase import UpdateProjectUsecase
from src.shared.domain.enums.role_enum import RoleEnum
from src.shared.helpers.errors.domain_errors import EntityError
from src.shared.helpers.errors.usecase_errors import ForbiddenAction, NoItemsFound
from src.shared.infra.repositories.project_repository_mock import ProjectRepositoryMock
from src.shared.infra.repositories.user_repository_mock import UserRepositoryMock

class Test_UpdateProjectUsecase:

    def _setup(self):

        repo = ProjectRepositoryMock()
        user_repo = UserRepositoryMock()
        user_repo.users[0] = user_repo.users[0].model_copy(update={"role": RoleEnum.ADMIN})
        usecase = UpdateProjectUsecase(repo=repo, user_repo=user_repo)
        return repo, user_repo, usecase

    def test_update_project_usecase(self):
        repo, user_repo, usecase = self._setup()

        updated_project = usecase(
            requester_user_id=user_repo.users[0].id,
            project_id=repo.projects[0].id,
            new_title="Dev bank",
            new_description="Projeto do processo seletivo para Dev Community"
        )

        assert updated_project.title == "Dev bank"
        assert updated_project.description == "Projeto do processo seletivo para Dev Community"

    def test_update_project_usecase_with_associates_and_display_image(self):
        repo, user_repo, usecase = self._setup()
        new_associates = [uuid.uuid4(), uuid.uuid4()]

        updated_project = usecase(
            requester_user_id=user_repo.users[0].id,
            project_id=repo.projects[0].id,
            new_title="Dev bank",
            new_description="Projeto do processo seletivo para Dev Community",
            new_associates=new_associates,
            new_display_image="https://exemplo.com/nova-imagem.png"
        )

        assert updated_project.associates == new_associates
        assert updated_project.display_image == "https://exemplo.com/nova-imagem.png"

    def test_update_project_usecase_forbidden(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(ForbiddenAction):
            usecase(
                requester_user_id=user_repo.users[1].id,
                project_id=repo.projects[0].id,
                new_title="Dev bank",
                new_description="Projeto do processo seletivo para Dev Community"
            )

    def test_update_project_usecase_requester_not_found(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(NoItemsFound):
            usecase(
                requester_user_id=uuid.uuid4(),
                project_id=repo.projects[0].id,
                new_title="Dev bank",
                new_description="Projeto do processo seletivo para Dev Community"
            )

    def test_update_project_usecase_not_found(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(NoItemsFound):
            usecase(
                requester_user_id=user_repo.users[0].id,
                project_id=uuid.uuid4(),
                new_title="Dev bank",
                new_description="Projeto do processo seletivo para Dev Community"
            )

    def test_update_project_usecase_wrong_project_id_type(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(EntityError):
            usecase(
                requester_user_id=user_repo.users[0].id,
                project_id="invalid",
                new_title="Dev bank",
                new_description="Projeto do processo seletivo para Dev Community"
            )

    def test_update_project_usecase_wrong_new_title(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(EntityError):
            usecase(
                requester_user_id=user_repo.users[0].id,
                project_id=repo.projects[0].id,
                new_title=1,
                new_description="Projeto do processo seletivo para Dev Community"
            )

    def test_update_project_usecase_wrong_new_description(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(EntityError):
            usecase(
                requester_user_id=user_repo.users[0].id,
                project_id=repo.projects[0].id,
                new_title="Dev bank",
                new_description=1
            )

    def test_update_project_usecase_wrong_new_associates_type(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(EntityError):
            usecase(
                requester_user_id=user_repo.users[0].id,
                project_id=repo.projects[0].id,
                new_title="Dev bank",
                new_description="Projeto do processo seletivo para Dev Community",
                new_associates="não é uma lista"
            )

    def test_update_project_usecase_wrong_new_display_image_type(self):
        repo, user_repo, usecase = self._setup()

        with pytest.raises(EntityError):
            usecase(
                requester_user_id=user_repo.users[0].id,
                project_id=repo.projects[0].id,
                new_title="Dev bank",
                new_description="Projeto do processo seletivo para Dev Community",
                new_display_image=123
            )