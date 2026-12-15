from .update_project_controller import UpdateProjectController
from .update_project_usecase import UpdateProjectUsecase
from src.shared.environments import Environments
from src.shared.helpers.external_interfaces.http_lambda_requests import LambdaHttpRequest, LambdaHttpResponse

repo = Environments.get_project_repo()()
user_repo = Environments.get_user_repo()()
usecase = UpdateProjectUsecase(repo=repo, user_repo=user_repo)
controller = UpdateProjectController(usecase)


def lambda_handler(event, context):
    httpRequest = LambdaHttpRequest(data=event)
    response = controller(httpRequest)
    httpResponse = LambdaHttpResponse(status_code=response.status_code, body=response.body, headers=response.headers)

    return httpResponse.toDict()
