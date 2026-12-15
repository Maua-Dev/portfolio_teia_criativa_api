import json
from src.modules.update_project.app.update_project_presenter import lambda_handler, repo, user_repo
from src.shared.domain.enums.role_enum import RoleEnum
from src.shared.helpers.auth.authorizer_user import build_authorizer_user_context

class Test_UpdateProjectPresenter:
    def _make_event(self, requester):
        existing_project_id = str(repo.projects[0].id)

        authorizer = {
            "iam": {
                "accessKey": "AKIA...",
                "accountId": "111122223333",
                "callerId": "AIDA...",
                "cognitoIdentity": None,
                "principalOrgId": None,
                "userArn": "arn:aws:iam::111122223333:user/example-user",
                "userId": "AIDA..."
            }
        }
        authorizer.update(build_authorizer_user_context(
            sub=str(requester.id),
            mail=requester.email,
            name=requester.user_name
        ))

        return {
            "version": "2.0",
            "routeKey": "$default",
            "rawPath": "/my/path",
            "rawQueryString": "parameter1=value1&parameter1=value2&parameter2=value",
            "cookies": [
                "cookie1",
                "cookie2"
            ],
            "headers": {
                "header1": "value1",
                "header2": "value1,value2"
            },
            "queryStringParameters": {
                "parameter1": "1"
            },
            "requestContext": {
                "accountId": "123456789012",
                "apiId": "<urlid>",
                "authentication": None,
                "authorizer": authorizer,
                "domainName": "<url-id>.lambda-url.us-west-2.on.aws",
                "domainPrefix": "<url-id>",
                "external_interfaces": {
                    "method": "PUT",
                    "path": "/my/path",
                    "protocol": "HTTP/1.1",
                    "sourceIp": "123.123.123.123",
                    "userAgent": "agent"
                },
                "requestId": "id",
                "routeKey": "$default",
                "stage": "$default",
                "time": "12/Mar/2020:19:03:58 +0000",
                "timeEpoch": 1583348638390
            },
            "body": json.dumps({
                "project_id": existing_project_id,
                "new_title": "Dev Bank",
                "new_description": "Projeto do processo seletivo para Dev Community"
            }),
            "pathParameters": None,
            "isBase64Encoded": None,
            "stageVariables": None
        }

    def test_update_project(self):
        user_repo.users[0] = user_repo.users[0].model_copy(update={"role": RoleEnum.ADMIN})
        event = self._make_event(user_repo.users[0])

        response = lambda_handler(event, None)

        assert response["statusCode"] == 200
        assert json.loads(response["body"])['title'] == 'Dev Bank'
        assert json.loads(response["body"])['description'] == 'Projeto do processo seletivo para Dev Community'
        assert json.loads(response["body"])['message'] == "the project was updated successfully"

    def test_update_project_forbidden(self):
        event = self._make_event(user_repo.users[1])
        response = lambda_handler(event, None)

        assert response["statusCode"] == 403