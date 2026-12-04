from dataclasses import dataclass


@dataclass(frozen=True)
class AuthCredentials:
    username: str | None = None
    password: str | None = None
    token: str | None = None
    moodle_url: str = "https://mdl.lntu.edu.ua"

    def is_token_auth(self) -> bool:
        return bool(self.token and self.token.strip())

    def is_password_auth(self) -> bool:
        return bool(self.username and self.username.strip() and self.password)

    def is_valid(self) -> bool:
        return self.is_token_auth() or self.is_password_auth()

    def validation_errors(self) -> list[dict[str, str]]:
        errors: list[dict[str, str]] = []
        if not self.moodle_url or not self.moodle_url.strip().startswith(
            ("http://", "https://")
        ):
            errors.append(
                {"field": "moodleUrl", "message": "Valid Moodle URL is required"}
            )

        if self.token is not None and not self.token.strip() and not self.username:
            errors.append({"field": "token", "message": "Token cannot be empty"})
            return errors

        if not self.is_valid():
            if self.token is None:
                if not self.username or not self.username.strip():
                    errors.append(
                        {"field": "username", "message": "Username is required"}
                    )
                if not self.password:
                    errors.append(
                        {"field": "password", "message": "Password is required"}
                    )
        return errors


@dataclass
class AccessSession:
    student_id: str
    full_name: str
    moodle_token: str
    moodle_url: str
    is_active: bool = True

    def invalidate(self) -> None:
        self.is_active = False
        self.moodle_token = ""

    def can_access_moodle(self) -> bool:
        return self.is_active and bool(self.moodle_token.strip())
