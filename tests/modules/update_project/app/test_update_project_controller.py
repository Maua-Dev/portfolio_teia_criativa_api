import uuid

from src.modules.update_project.app.update_project_controller import UpdateProjectController
from src.modules.update_project.app.update_project_usecase import UpdateProjectUsecase
from src.shared.domain.enums.role_enum import RoleEnum
from src.shared.helpers.auth.authorizer_user import USER_FROM_AUTHORIZER_KEY
from src.shared.helpers.external_interfaces.http_models import HttpRequest
from src.shared.infra.repositories.project_repository_mock import ProjectRepositoryMock
from src.shared.infra.repositories.user_repository_mock import UserRepositoryMock


class Test_UpdateProjectController:

    def _setup(self):
        repo = ProjectRepositoryMock()
        user_repo = UserRepositoryMock()
        user_repo.users[0] = user_repo.users[0].model_copy(update={"role": RoleEnum.ADMIN})
        usecase = UpdateProjectUsecase(repo=repo, user_repo=user_repo)
        controller = UpdateProjectController(usecase=usecase)
        return repo, user_repo, controller

    def test_update_project_controller(self):
        repo, user_repo, controller = self._setup()

        existing_project_id = str(repo.projects[0].id)

        request = HttpRequest(body={
            'project_id': existing_project_id,
            'new_title': 'Dev bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 200
        assert response.body['project_id'] == existing_project_id
        assert response.body['title'] == 'Dev bank'
        assert response.body['description'] == 'Projeto do processo seletivo para Dev Community'
        assert response.body['message'] == "the project was updated successfully"

    def test_update_project_controller_authorized(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Novo título',
            'new_description': 'Nova descrição',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 200
        assert response.body['title'] == 'Novo título'

    def test_update_project_controller_forbidden(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Novo título',
            'new_description': 'Nova descrição',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[1].id)}
        })

        response = controller(request=request)

        assert response.status_code == 403

    def test_update_project_controller_with_optional_fields(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            'new_associates': [str(uuid.uuid4()), str(uuid.uuid4())],
            'new_display_image': 'https://exemplo.com/nova-imagem.png',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 200
        assert response.body['title'] == 'Dev bank'

    def test_update_project_controller_only_new_associates(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            'new_associates': [str(uuid.uuid4())],
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 200

    def test_update_project_controller_only_new_display_image(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            'new_display_image': 'https://exemplo.com/nova-imagem.png',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 200

    def test_update_project_controller_wrong_type_new_associates(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            'new_associates': 'não é uma lista',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "The field 'new_associates' has the wrong type. Received: 'str'. Expected: 'list'."

    def test_update_project_controller_invalid_new_associates_item(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            'new_associates': ['não-é-um-uuid'],
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "Field new_associates is not valid"

    def test_update_project_controller_wrong_type_new_display_image(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            'new_display_image': 123,
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "The field 'new_display_image' has the wrong type. Received: 'int'. Expected: 'str'."

    def test_update_project_controller_missing_project_id(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community'
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "Field project_id is missing"

    def test_update_project_controller_missing_new_title(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_description': 'Projeto do processo seletivo para Dev Community'
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "Field new_title is missing"

    def test_update_project_controller_missing_new_description(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank'
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "Field new_description is missing"

    def test_update_project_controller_wrong_type_project_id(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': 123,
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community'
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "The field 'project_id' has the wrong type. Received: 'int'. Expected: 'str'."

    def test_update_project_controller_wrong_type_new_title(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 123,
            'new_description': 'Projeto do processo seletivo para Dev Community'
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "The field 'new_title' has the wrong type. Received: 'int'. Expected: 'str'."

    def test_update_project_controller_wrong_type_new_description(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 123
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "The field 'new_description' has the wrong type. Received: 'int'. Expected: 'str'."

    def test_update_project_controller_invalid_project_id_format(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': 'não-é-um-uuid',
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community'
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "Field project_id is not valid"

    def test_update_project_controller_missing_authorizer_user(self):
        repo, user_repo, controller = self._setup()
        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community'
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == f"Field {USER_FROM_AUTHORIZER_KEY} is missing"

    def test_update_project_controller_missing_sub(self):
        repo, user_repo, controller = self._setup()
        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            USER_FROM_AUTHORIZER_KEY: {}
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "Field sub is missing"

    def test_update_project_controller_wrong_type_sub(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            USER_FROM_AUTHORIZER_KEY: {'sub': 123}
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "The field 'sub' has the wrong type. Received: 'int'. Expected: 'str'."

    def test_update_project_controller_invalid_sub_format(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            USER_FROM_AUTHORIZER_KEY: {'sub': 'não-é-um-uuid'}
        })

        response = controller(request=request)

        assert response.status_code == 400
        assert response.body == "Field user_id is not valid"

    def test_update_project_controller_requester_id_not_found(self):
        repo, user_repo, controller = self._setup()

        request = HttpRequest(body={
            'project_id': str(repo.projects[0].id),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(uuid.uuid4())}
        })

        response = controller(request=request)

        assert response.status_code == 404
        assert response.body == 'No items found for user_id'

    def test_update_project_controller_not_found(self):
        repo, user_repo, controller = self._setup()
        request = HttpRequest(body={
            'project_id': str(uuid.uuid4()),
            'new_title': 'Dev Bank',
            'new_description': 'Projeto do processo seletivo para Dev Community',
            USER_FROM_AUTHORIZER_KEY: {'sub': str(user_repo.users[0].id)}
        })

        response = controller(request=request)

        assert response.status_code == 404
        assert response.body == 'No items found for project_id'