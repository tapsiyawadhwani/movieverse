from .admin import router as admin_router
from .auth import router as auth_router
from .users import router as users_router
from .movies import router as movies_router
from .genres import router as genres_router
from .people import router as people_router
from .reviews import router as reviews_router
__all__ = [
    "auth_router",
    "users_router",
    "admin_router",
]