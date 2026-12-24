from fastapi import HTTPException, status
from app.core.security import create_access_token, verify_password
from app.modules.user.mapper import to_user_model
from app.modules.user.repository import UserRepository
from app.modules.user.schemas import TokenResponse


class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def create_user(self, user_data):
        if self.user_repo.get_by_email(user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email déjà utilisé",
            )
        user = to_user_model(user_data)
        return self.user_repo.create(user)

    def login(self, payload):
        user = self.user_repo.get_by_email(payload.email)
        if not user or not verify_password(payload.password, user.mot_de_passe_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email ou mot de passe incorrect",
            )
        if not user.actif:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Compte désactivé",
            )

        token = create_access_token(sub=str(user.id), role=user.role.value)
        return TokenResponse(access_token=token)