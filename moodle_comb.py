import requests

from moodle_test import AccessToken

username = "volchuk.a0311.121.24@lntu.edu.ua"
password = "2876587qwertyA1"

auth = AccessToken(username=username, password=password)
token = auth.creds_valid()


def get_user_info(token: str, username: str) -> dict:
    URL = "https://mdl.lntu.edu.ua/webservice/rest/server.php"

    params = {
        "wstoken": token,
        "wsfunction": "core_user_get_users_by_field",
        "moodlewsrestformat": "json",
        "field": "username",
        "values[0]": username,
    }
    return requests.post(URL, data=params).json()


print(get_user_info(token, username))
