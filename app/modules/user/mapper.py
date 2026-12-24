from app.core.security import hash_password
from app.modules.user.models import RoleEnum, Utilisateur as User
from app.modules.user.schemas import RegisterRequest, UserResponse


def to_user_model(user_data: RegisterRequest) -> User:
    return User(
        email=user_data.email,
        mot_de_passe_hash=hash_password(user_data.password),
        role=RoleEnum.CLIENT_EXPEDITEUR,
    )


def to_user_response(user: User) -> UserResponse:
    return UserResponse(
        id=user.id,
        email=user.email,
        role=user.role,
        actif=user.actif,
        id_livreur=user.id_livreur,
        id_client_expediteur=user.id_client_expediteur,
        date_creation=user.date_creation,
        date_modification=user.date_modification,
    )