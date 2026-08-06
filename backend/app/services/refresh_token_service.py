from app.core.exceptions import AppException
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_refresh_token,
)
from app.models.refresh_token import RefreshToken
from app.repositories.refresh_token_repository import (
    RefreshTokenRepository,
)
from app.repositories.user_repository import UserRepository


class RefreshTokenService:
    def __init__(
        self,
        refresh_repository: RefreshTokenRepository,
        user_repository: UserRepository,
    ):
        self.refresh_repository = refresh_repository
        self.user_repository = user_repository

    def create_tokens(self, user):
        access_token = create_access_token(str(user.id))
        refresh_token, expires_at = create_refresh_token(str(user.id))

        token = RefreshToken(
            token=refresh_token,
            expires_at=expires_at,
            user_id=user.id,
        )

        self.refresh_repository.create(token)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
        }

    def refresh(self, refresh_token: str):
        payload = decode_refresh_token(refresh_token)

        if payload is None:
            raise AppException(
                "Invalid refresh token",
                401,
            )

        stored_token = self.refresh_repository.get_by_token(
            refresh_token
        )

        if stored_token is None:
            raise AppException(
                "Refresh token not found",
                401,
            )

        if stored_token.revoked:
            raise AppException(
                "Refresh token revoked",
                401,
            )

        user = self.user_repository.get_by_id(
            stored_token.user_id
        )

        if user is None:
            raise AppException(
                "User not found",
                401,
            )

        return self.create_tokens(user)

    def logout(self, refresh_token: str):
        token = self.refresh_repository.get_by_token(
            refresh_token
        )

        if token is None:
            raise AppException(
                "Refresh token not found",
                404,
            )

        self.refresh_repository.revoke(token)

    def refresh(self, refresh_token: str):
        payload = decode_refresh_token(refresh_token)

        if payload is None:
            raise AppException(
            "Invalid refresh token",
            401,
        )

        stored_token = self.refresh_repository.get_by_token(
        refresh_token
        )

        if stored_token is None:
            raise AppException(
            "Refresh token not found",
            401,
        )

        if stored_token.revoked:
            raise AppException(
            "Refresh token revoked",
            401,
        )

        user = self.user_repository.get_by_id(
        stored_token.user_id
        )

        if user is None:
            raise AppException(
            "User not found",
            401,
        )

    # Revoke the old refresh token
        self.refresh_repository.revoke(stored_token)

    # Create and store a new access/refresh token pair
        return self.create_tokens(user)