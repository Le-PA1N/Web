from dataclasses import dataclass


class AuthCredentials:
    username: str | None = None
    password: str | None = None
    token: str | None = None

    def token_valid(self) -> bool:
        return bool(self.token and self.token.strip())

    def is_valid(self) -> bool:
        creds_valid = bool(self.username and self.password)
        return creds_valid


@dataclass
class AccessSession:
    student_id: str
    moodle_token: str
    is_active: bool = True

    def invalidate(self) -> None:
        self.is_active = False
        self.moodle_token = ""

    def can_access_moodle(self) -> bool:
        return self.is_active and bool(self.moodle_token)
