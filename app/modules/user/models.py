import enum
from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Enum, ForeignKey, Integer, String
from app.core.database import Base


class RoleEnum(str, enum.Enum):
    GESTIONNAIRE = "GESTIONNAIRE"
    LIVREUR = "LIVREUR"
    CLIENT_EXPEDITEUR = "CLIENT_EXPEDITEUR"


class Utilisateur(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    mot_de_passe_hash = Column(String(255), nullable=False)
    role = Column(Enum(RoleEnum), nullable=False, default=RoleEnum.CLIENT_EXPEDITEUR)
    actif = Column(Boolean, default=True, nullable=False)

    id_livreur = Column(Integer, ForeignKey("livreurs.id"), unique=True, nullable=True)
    id_client_expediteur = Column(Integer, ForeignKey("clients.id"), unique=True, nullable=True)

    date_creation = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    date_modification = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )