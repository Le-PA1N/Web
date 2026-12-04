from dataclasses import dataclass, field


@dataclass(frozen=True)
class ValidationDetail:
    field: str
    message: str

    def to_dict(self) -> dict[str, str]:
        return {"field": self.field, "message": self.message}


class DomainError(Exception):
    def __init__(
        self,
        error: str,
        code: str,
        message: str,
        details: list[ValidationDetail] | None = None,
    ) -> None:
        super().__init__(message)
        self.error = error
        self.code = code
        self.message = message
        self.details = details or []


class DomainValidationError(DomainError):
    def __init__(
        self,
        code: str,
        message: str,
        details: list[ValidationDetail] | None = None,
    ) -> None:
        super().__init__(
            error="ValidationError",
            code=code,
            message=message,
            details=details,
        )


class NotFoundDomainError(DomainError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(error="NotFoundError", code=code, message=message)


class AuthenticationDomainError(DomainError):
    def __init__(
        self,
        code: str,
        message: str,
        details: list[ValidationDetail] | None = None,
    ) -> None:
        super().__init__(
            error="AuthenticationError",
            code=code,
            message=message,
            details=details,
        )


class ExternalIntegrationError(DomainError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(error="ExternalIntegrationError", code=code, message=message)


class ConflictDomainError(DomainError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(error="ConflictError", code=code, message=message)
