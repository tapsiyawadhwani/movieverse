from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import AppException
from app.repositories.refresh_token_repository import (
    RefreshTokenRepository,
)
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    UserResponse,
)
from app.schemas.refresh_token import (
    RefreshTokenRequest,
    TokenResponse,
)
from app.services.auth_service import AuthService
from app.services.refresh_token_service import (
    RefreshTokenService,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db),
):
    service = AuthService(db)

    try:
        return service.register(request)

    except ValueError as exc:
        raise AppException(
            message=str(exc),
            status_code=status.HTTP_400_BAD_REQUEST,
        )


@router.post(
    "/login",
    response_model=TokenResponse,
)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    service = AuthService(db)

    try:
        return service.login(request)

    except ValueError as exc:
        raise AppException(
            message=str(exc),
            status_code=status.HTTP_401_UNAUTHORIZED,
        )


@router.post(
    "/refresh",
    response_model=TokenResponse,
)
def refresh(
    request: RefreshTokenRequest,
    db: Session = Depends(get_db),
):
    service = RefreshTokenService(
        RefreshTokenRepository(db),
        UserRepository(db),
    )

    return service.refresh(request.refresh_token)


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
)
def logout(
    request: RefreshTokenRequest,
    db: Session = Depends(get_db),
):
    service = RefreshTokenService(
        RefreshTokenRepository(db),
        UserRepository(db),
    )

    service.logout(request.refresh_token)