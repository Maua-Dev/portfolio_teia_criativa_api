import json

from src.modules.delete_project.app.delete_project_presenter import lambda_handler, repo


class Test_DeleteProjectPresenter:

    def test_delete_project(self):
        existing_project = repo.projects[0]
        project_id = str(existing_project.id)
        expected_title = existing_project.title
        expected_description = existing_project.description
        expected_associates = existing_project.associates
        expected_display_image = existing_project.display_image

        event = {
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
                "authorizer": {
                    "iam": {
                        "accessKey": "AKIA...",
                        "accountId": "111122223333",
                        "callerId": "AIDA...",
                        "cognitoIdentity": None,
                        "principalOrgId": None,
                        "userArn": "arn:aws:iam::111122223333:user/example-user",
                        "userId": "AIDA..."
                    }
                },
                "domainName": "<url-id>.lambda-url.us-west-2.on.aws",
                "domainPrefix": "<url-id>",
                "external_interfaces": {
                    "method": "DELETE",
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
            "body": json.dumps({"project_id": project_id}),
            "pathParameters": None,
            "isBase64Encoded": None,
            "stageVariables": None
        }

        response = lambda_handler(event, None)

        expected = {
            'project_id': project_id,
            'title': expected_title,
            'description': expected_description,
            'associates': expected_associates,
            'display_image': expected_display_image,
            'message': 'the project was deleted successfully'
        }

        assert json.loads(response["body"]) == expected
        assert response["statusCode"] == 200