from types import SimpleNamespace

from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)
from app.modules.user.mapper import to_user_model
from app.modules.user.models import RoleEnum

def test_hash_and_verify_password():
    password = "password123"
    hashed_password = hash_password(password)

    assert verify_password(password, hashed_password)
    assert verify_password("wrongpassword", hashed_password) is False


def test_create_and_decode_access_token():
    token = create_access_token(sub="42", role=RoleEnum.CLIENT_EXPEDITEUR.value)
    payload = decode_access_token(token)

    assert payload["sub"] == "42"
    assert payload["role"] == RoleEnum.CLIENT_EXPEDITEUR.value
    assert "exp" in payload

def test_to_user_model_hashes_password_and_sets_default_role():

    data = SimpleNamespace(
        email="test@tawsil.ma", 
        password="password123"
    )
    user = to_user_model(data)

    assert user.email == "test@tawsil.ma"
    assert verify_password("password123", user.mot_de_passe_hash)
    assert user.role == RoleEnum.CLIENT_EXPEDITEUR.value

