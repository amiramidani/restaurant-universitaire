import datetime
from typing import Literal, Optional

from pydantic import BaseModel


class Etudiant(BaseModel):
    """Un étudiant et sa carte du restaurant (Étudiant + CarteRestaurant)."""
    id_etudiant: str
    numero_carte: Optional[str] = None  # None : pas de carte du restaurant (RM-01)
    solde_tickets: int = 0
    resident_cite: bool = False


class ServiceRepas(BaseModel):
    """Un service : le déjeuner (MIDI) ou le dîner (SOIR) d'un jour donné."""
    id_service: str
    date_service: datetime.date
    type: Literal["dejeuner", "diner"]


class DemandeReservation(BaseModel):
    """Ce que l'on envoie avec POST /reservations (contrat d'API)."""
    idEtudiant: str
    idService: str

    model_config = {"json_schema_extra": {"examples": [
        {"idEtudiant": "ETU-042", "idService": "SRV-2026-03-03-MIDI"}]}}


class ReservationCreee(BaseModel):
    """La réponse 201 du contrat d'API."""
    idReservation: str
    idEtudiant: str
    idService: str
    statut: Literal["active"] = "active"
    soldeTicketsApresReservation: int


class Erreur(BaseModel):
    """La réponse 400 du contrat d'API."""
    code: str
    message: str