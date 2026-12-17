"""US-01 — Réserver un repas : un test par exemple de la story
(docs/stories/US-01-reserver-un-repas.md, tableau des exemples).
Chaque exemple a deux tests : test_regle (le Service, sans HTTP) et test_contrat (l'API)."""
import datetime

import pytest

from app.modeles import DemandeReservation
from app.service import RegleNonRespectee
from tests.conftest import remplir


def le(jour, heure, minute=0):
    """Une date et heure de mars 2026 : le(2, 9) = lundi 2 mars à 09h00."""
    return datetime.datetime(2026, 3, jour, heure, minute)


# Les services utilisés : déjeuner (MIDI) ou dîner (SOIR)
DEJ_MAR_3, DIN_MAR_3 = "SRV-2026-03-03-MIDI", "SRV-2026-03-03-SOIR"
DEJ_MER_4 = "SRV-2026-03-04-MIDI"
DIN_LUN_2 = "SRV-2026-03-02-SOIR"

EXEMPLES = [
    # n°  maintenant     rôle            étudiant   service                  remplissage            décision    code
    (1,  le(2, 9),      "etudiant",     "ETU-001", DEJ_MAR_3,               None,                  "acceptée", 201),
    (2,  le(2, 9),      "etudiant",     "ETU-004", DEJ_MAR_3,               None,                  "RM-04",    400),
    (3,  le(2, 9),      "etudiant",     "ETU-006", DEJ_MAR_3,               None,                  "RM-01",    400),
    (4,  le(2, 9),      "etudiant",     "ETU-003", DEJ_MAR_3,               None,                  "RM-05",    400),
    (5,  le(2, 9),      "etudiant",     "ETU-003", DIN_MAR_3,               None,                  "acceptée", 201),
    (6,  le(2, 9),      "etudiant",     "ETU-001", "SRV-2026-03-08-MIDI",   None,                  "RM-10",    400),
    (7,  le(2, 9),      "etudiant",     "ETU-001", "SRV-2026-03-07-SOIR",   None,                  "RM-10",    400),
    (8,  le(2, 9),      "etudiant",     "ETU-001", "SRV-2026-03-09-MIDI",   None,                  "acceptée", 201),
    (9,  le(2, 9),      "etudiant",     "ETU-001", "SRV-2026-03-10-MIDI",   None,                  "RM-11",    400),
    (10, le(2, 9),      "etudiant",     "ETU-001", DEJ_MER_4,               (DEJ_MER_4, 800, 0),   "RM-12",    400),
    (11, le(2, 9),      "etudiant",     "ETU-001", DIN_LUN_2,               (DIN_LUN_2, 300, 0),   "RM-12",    400),
    (12, le(2, 17, 59), "etudiant",     "ETU-001", DEJ_MAR_3,               None,                  "acceptée", 201),
    (13, le(2, 18),     "etudiant",     "ETU-001", DEJ_MAR_3,               None,                  "RM-13",    400),
    (14, le(3, 9, 59),  "etudiant",     "ETU-001", DIN_MAR_3,               None,                  "acceptée", 201),
    (15, le(3, 10),     "etudiant",     "ETU-001", DIN_MAR_3,               None,                  "RM-14",    400),
    (16, le(2, 17),     "etudiant",     "ETU-001", DIN_MAR_3,               (DIN_MAR_3, 200, 0),   "RM-15",    400),
    (17, le(2, 17),     "etudiant",     "ETU-002", DIN_MAR_3,               (DIN_MAR_3, 200, 0),   "acceptée", 201),
    (18, le(2, 18),     "etudiant",     "ETU-001", DIN_MAR_3,               (DIN_MAR_3, 200, 0),   "acceptée", 201),
    (19, le(5, 15),     "etudiant",     "ETU-005", "SRV-2026-03-06-SOIR",   None,                  "RM-22",    400),
    (20, le(19, 9),     "etudiant",     "ETU-005", "SRV-2026-03-19-SOIR",   None,                  "acceptée", 201),
    (21, le(2, 19),     "gestionnaire", "ETU-001", DEJ_MAR_3,               None,                  "acceptée", 201),
    (22, le(2, 9),      "gestionnaire", "ETU-004", DEJ_MAR_3,               None,                  "RM-04",    400),
    (23, le(2, 9),      "gestionnaire", "ETU-001", DEJ_MER_4,               (DEJ_MER_4, 800, 0),   "RM-12",    400),
]
# remplissage : (service, réservations de non-résidents, réservations de résidents) déjà prises

par_exemple = pytest.mark.parametrize(
    "n, maintenant, role, etudiant, id_service, remplissage, attendu, code", EXEMPLES,
    ids=[f"exemple {e[0]}" for e in EXEMPLES])


def preparer(depot, horloge, maintenant, remplissage):
    """Met en place la situation de l'exemple : l'heure, et les places déjà prises."""
    horloge.maintenant = maintenant
    if remplissage:
        id_service, non_residents, residents = remplissage
        remplir(depot, id_service, non_residents, residents=False)
        remplir(depot, id_service, residents, residents=True)


def decision(service, role, etudiant, id_service):
    """« acceptée », ou le message de refus (qui cite la règle)."""
    demande = DemandeReservation(idEtudiant=etudiant, idService=id_service)
    try:
        service.demander_reservation(demande, role)
        return "acceptée"
    except RegleNonRespectee as refus:
        return str(refus)


@par_exemple
def test_regle(service, depot, horloge, n, maintenant, role, etudiant, id_service,
               remplissage, attendu, code):
    """Le Service, sans HTTP : la bonne décision, pour la bonne règle."""
    preparer(depot, horloge, maintenant, remplissage)
    assert attendu in decision(service, role, etudiant, id_service)


@par_exemple
def test_contrat(client, depot, horloge, n, maintenant, role, etudiant, id_service,
                 remplissage, attendu, code):
    """L'API : même demande, même code HTTP que dans la story, et une réponse du contrat."""
    preparer(depot, horloge, maintenant, remplissage)
    reponse = client.post("/reservations", headers={"X-Role": role},
                          json={"idEtudiant": etudiant, "idService": id_service})
    assert reponse.status_code == code
    if code == 201:
        assert reponse.json()["statut"] == "active"
    else:
        assert attendu in reponse.json()["message"]