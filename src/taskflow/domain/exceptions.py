class DomainError(Exception):
    default_code: str = "domain_error"

    def __init__(self, message: str, code: str | None = None) -> None:
        self.message = message
        self.code = code or self.default_code
        super().__init__(message)

    def __str__(self):
        return f'{self.code}: {self.message}'


class NotFoundError(DomainError):
    default_code = "not_found"


class DomainValidationError(DomainError):
    default_code = "domain_validation_error"


class InvalidStatusError(DomainError):
    default_code = "invalid_status"


class AccessDeniedError(DomainError):
    default_code = "access_denied"
