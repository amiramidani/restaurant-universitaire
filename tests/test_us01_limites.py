"""Tests complémentaires US-01 : cas limites non couverts par les exemples principaux.

Ces tests utilisent les fixtures du TP4 (tests/conftest.py) et ne modifient
pas les fichiers écrits par les autres membres de l'équipe.
"""

import datetime

from app.modeles import Etudiant
from tests.conftest import remplir


def demander(client, id_etudiant, id_service, role="etudiant"):
    return client.post(
        "/reservations",
        headers={"X-Role": role},
        json={"idEtudiant": id_etudiant, "idService": id_service},
    )


def test_demande_incomplete_renvoie_400(client):
    """Un champ obligatoire manquant ne doit jamais créer de réservation."""
    reponse = client.post("/reservations", json={"idEtudiant": "ETU-001"})
    assert reponse.status_code == 400
    assert reponse.json()["code"] == "DEMANDE_MAL_ECRITE"


def test_etudiant_inconnu_refuse_sans_debit(client, depot):
    """Seuls les étudiants enregistrés, titulaires d'une carte, sont admis."""
    reponse = demander(client, "ETU-INCONNU", "SRV-2026-03-03-MIDI")
    assert reponse.status_code == 400
    assert reponse.json()["code"] == "ETUDIANT_NON_ELIGIBLE"
    assert depot.lire_etudiant("ETU-001").solde_tickets == 2


def test_date_impossible_dans_identifiant_service(client, depot):
    """Un service impossible (30 février) doit être refusé proprement."""
    reponse = demander(client, "ETU-001", "SRV-2026-02-30-MIDI")
    assert reponse.status_code == 400
    assert reponse.json()["code"] == "SERVICE_INVALIDE"
    assert depot.lire_etudiant("ETU-001").solde_tickets == 2


def test_service_deja_passe_refuse(client, depot, horloge):
    """Un étudiant ne peut pas réserver un service daté dans le passé."""
    horloge.maintenant = datetime.datetime(2026, 3, 4, 9, 0)
    reponse = demander(client, "ETU-001", "SRV-2026-03-03-MIDI")
    assert reponse.status_code == 400
    assert reponse.json()["code"] == "HORS_FENETRE"
    assert depot.lire_etudiant("ETU-001").solde_tickets == 2


def test_101_residents_utilisent_une_place_generale(client, depot):
    """Au-delà de 100 résidents, les suivants occupent les places générales.

    101 résidents + 198 non-résidents = 299 réservations.
    Les places générales occupées valent 198 + 1 = 199 sur 200.
    Un dernier non-résident peut donc réserver (total 300).
    """
    id_service = "SRV-2026-03-03-SOIR"
    remplir(depot, id_service, 101, residents=True)
    remplir(depot, id_service, 198, residents=False)

    reponse = demander(client, "ETU-001", id_service)
    assert reponse.status_code == 201
    assert depot.compter_reservations(id_service) == (101, 199)
    assert depot.lire_etudiant("ETU-001").solde_tickets == 1


def test_trois_absences_sur_deux_mois_ne_suspendent_pas(client, depot):
    """Deux absences en février + une en mars ne déclenchent pas RM-22."""
    depot.ajouter_etudiant(
        Etudiant(id_etudiant="ETU-007", numero_carte="CARTE-007", solde_tickets=2)
    )
    for id_service in (
        "SRV-2026-02-20-MIDI",
        "SRV-2026-02-21-MIDI",
        "SRV-2026-03-02-MIDI",
    ):
        depot.ajouter_reservation("ETU-007", id_service, statut="absente")

    reponse = demander(client, "ETU-007", "SRV-2026-03-03-MIDI")
    assert reponse.status_code == 201
    assert depot.lire_etudiant("ETU-007").solde_tickets == 1
