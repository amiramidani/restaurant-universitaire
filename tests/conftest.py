import datetime

import pytest
from fastapi.testclient import TestClient

from app.depot import Depot
from app.main import creer_app
from app.modeles import Etudiant
from app.service import ServiceReservation

LUNDI_2_MARS_9H = datetime.datetime(2026, 3, 2, 9, 0)


class Horloge:
    """L'heure actuelle vue par l'application. Chaque test la règle sur sa situation."""

    def __init__(self):
        self.maintenant = LUNDI_2_MARS_9H

    def __call__(self):
        return self.maintenant


@pytest.fixture
def horloge():
    return Horloge()


@pytest.fixture
def depot():
    """Étant donné (la situation des exemples de US-01) :
    · ETU-001 : carte, 2 tickets, non résident
    · ETU-002 : carte, 2 tickets, résident de la cité
    · ETU-003 : carte, 3 tickets, a déjà réservé le déjeuner du mardi 3 mars
    · ETU-004 : carte, 0 ticket
    · ETU-005 : carte, 5 tickets, absent aux déjeuners des 2, 3 et 5 mars (3e absence le 5 mars)
    · ETU-006 : pas de carte du restaurant"""
    depot = Depot()
    depot.ajouter_etudiants([
        Etudiant(id_etudiant="ETU-001", numero_carte="CARTE-001", solde_tickets=2),
        Etudiant(id_etudiant="ETU-002", numero_carte="CARTE-002", solde_tickets=2, resident_cite=True),
        Etudiant(id_etudiant="ETU-003", numero_carte="CARTE-003", solde_tickets=3),
        Etudiant(id_etudiant="ETU-004", numero_carte="CARTE-004", solde_tickets=0),
        Etudiant(id_etudiant="ETU-005", numero_carte="CARTE-005", solde_tickets=5),
        Etudiant(id_etudiant="ETU-006", numero_carte=None, solde_tickets=0),
    ])
    depot.ajouter_reservation("ETU-003", "SRV-2026-03-03-MIDI")
    for jour in ("02", "03", "05"):
        depot.ajouter_reservation("ETU-005", f"SRV-2026-03-{jour}-MIDI", statut="absente")
    return depot


def remplir(depot, id_service, nombre, residents=False):
    """Ajoute `nombre` réservations d'autres étudiants au service."""
    prefixe = "RES" if residents else "AUT"
    autres = [Etudiant(id_etudiant=f"{prefixe}-{id_service}-{i}", numero_carte=f"C-{prefixe}-{id_service}-{i}",
                       solde_tickets=0, resident_cite=residents) for i in range(nombre)]
    depot.ajouter_etudiants(autres)
    depot.ajouter_reservations([(e.id_etudiant, id_service, "active") for e in autres])


@pytest.fixture
def service(depot, horloge):
    """Le Service seul, sans HTTP."""
    return ServiceReservation(depot, horloge)


@pytest.fixture
def client(depot, horloge):
    """Un client qui envoie de vraies requêtes HTTP à l'API."""
    return TestClient(creer_app(depot, horloge))