from types import SimpleNamespace
import unittest

from fastapi.testclient import TestClient

from app.main import app
from app.modules.user.dependencies import get_current_user
from app.modules.zones.router import get_zone_service
from app.modules.zones.service import ZoneService
from app.core.security import create_access_token
from app.modules.user.models import RoleEnum


class FakeZoneRepository:
    def __init__(self):
        self.called_create_method = False
    
    def create(self, Zone):
        self.called_create_method = True
        Zone.id = 1
        return Zone

class TestZoneFlow(unittest.TestCase):

    def setUp(self):
        self.fake_repo_zone = FakeZoneRepository()
        self.zone_service = ZoneService(zone_repository=self.fake_repo_zone)

        app.dependency_overrides[get_zone_service] = lambda: self.zone_service
        app.dependency_overrides[get_current_user] = lambda: SimpleNamespace(
            id=1,
            email="admin@tawsil.ma",
            role=RoleEnum.GESTIONNAIRE,
            actif=True,
        )
        self.client = TestClient(app)

    def test_create_zone(self):
        token = create_access_token(sub="1", role=RoleEnum.GESTIONNAIRE.value)
        response = self.client.post(
            "/zones/", json={"name": "Test Zone", "code_postal": "46000"},
            headers={"Authorization": f"Bearer {token}"},
        )

        self.assertEqual(response.status_code, 201)
        self.assertTrue(self.fake_repo_zone.called_create_method)


    def tearDown(self):
        app.dependency_overrides.clear()