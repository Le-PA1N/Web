from dataclasses import dataclass

import requests


def get_user_token(username, password) -> str:

    params = {
        "username": username,
        "password": password,
        "service": "moodle_mobile_app",
    }
    response = requests.post(URL, data=params)
    return response.json()["token"]


@dataclass
class AccessToken:
    URL: str = "https://mdl.lntu.edu.ua/login/token.php"
    username: str | None = None
    password: str | None = None
    user_token: str | None = None

    def creds_valid(self) -> str:
        params = {
            "username": self.username,
            "password": self.password,
            "service": "moodle_mobile_app",
        }
        return requests.post(self.URL, data=params).json()["token"]
