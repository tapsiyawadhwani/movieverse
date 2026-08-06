from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.refresh_token_repository import (
    RefreshTokenRepository,
)
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
)
from app.services.refresh_token_service import (
    RefreshTokenService,
)


class AuthService:
    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)

        self.refresh_service = RefreshTokenService(
            RefreshTokenRepository(db),
            self.user_repository,
        )

    def register(self, request: RegisterRequest) -> User:
        if self.user_repository.get_by_email(request.email):
            raise ValueError("Email already exists")

        if self.user_repository.get_by_username(request.username):
            raise ValueError("Username already exists")

        user = User(
            username=request.username,
            email=request.email,
            hashed_password=hash_password(request.password),
        )

        return self.user_repository.create(user)

    def login(self, request: LoginRequest):
        user = self.user_repository.get_by_email(request.email)

        if user is None:
            raise ValueError("Invalid email or password")

        if not verify_password(
            request.password,
            user.hashed_password,
        ):
            raise ValueError("Invalid email or password")

        return self.refresh_service.create_tokens(user)