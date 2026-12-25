from app.core.security import create_access_token
from app.modules.user.models import RoleEnum


def auth_header(sub , role):
    token = create_access_token(sub=sub, role=role)
    return {"Authorization": f"Bearer {token}"}

def protected_routes_token_require(client):
    assert client.get("/auth/me").status_code == 401
    assert client.get("/colis/").status_code == 401

def test_register_and_login(client):
    payload = {
        "email": "integration_user@tawsil.ma",
        "password": "password123",
        "nom": "Lebrini",
        "prenom": "Amine",
        "telephone": "0612345678",
        "adresse": "Safi, Morocco",
    }

    register_response = client.post(
        "/auth/register",
        json=payload
    )
    print(register_response.json())
    assert register_response.status_code in (200, 201, 400)

    login_response = client.post(
        "/auth/login",
        json=payload
    )

    assert login_response.status_code == 200

    data = login_response.json()

    me_response = client.get(
        "/auth/me",
        headers={
            "Authorization": f"Bearer {data['access_token']}"
        }
    )

    assert me_response.status_code == 200
    assert me_response.json()["email"] == payload["email"]


def test_client_expediteur_forbidden_on_admin_routes(client):

    login_res = client.post(
        "/auth/login",
        json={"email": "integration_user@tawsil.ma", "password": "password123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.delete("/colis/1", headers=headers)
    assert response.status_code == 403
