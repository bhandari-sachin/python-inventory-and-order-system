class DomainError(Exception):
    pass

class NotFound(DomainError):
    pass

class OutOfStock(DomainError):
    pass

class AccessDenied(DomainError):
    pass
