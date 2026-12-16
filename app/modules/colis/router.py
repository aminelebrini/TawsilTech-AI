from typing import Literal, Optional
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.clients.repository import ClientRepository
from app.modules.colis import mapper
from app.modules.colis.repository import ColisRepository
from app.modules.colis.schemas import ColisCreate, ColisResponse, HistoriqueResponse
from app.modules.colis.service import ColisService
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.zones.repository import ZoneRepository

router = APIRouter(prefix="/colis", tags=["Colis - Client Expéditeur"])


def get_colis_service(db: Session = Depends(get_db)):
    return ColisService(
        colis_repo=ColisRepository(db),
        client_repo=ClientRepository(db),
        destinataire_repo=DestinataireRepository(db),
        zone_repo=ZoneRepository(db),
    )

