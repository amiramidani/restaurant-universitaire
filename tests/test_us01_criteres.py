"""US-01 — Réserver un repas : un test par critère d'acceptation
(docs/stories/US-01-reserver-un-repas.md, section « Critères d'acceptation »).
Situation de départ : tests/conftest.py ; par défaut, nous sommes le lundi 2 mars 2026 à 09h00."""
import datetime

from tests.conftest import remplir


def reserver(client, etudiant, id_service, role="etudiant"):
    return client.post("/reservations", headers={"X-Role": role},
                       json={"idEtudiant": etudiant, "idService": id_service})


def test_critere_1_reservation_confirmee_et_un_ticket_debite(client, depot):
    # Étant donné : ETU-001 a une carte valide avec 2 tickets ; le déjeuner du mardi 3 mars est ouvert
    # Quand : l'étudiant réserve
    reponse = reserver(client, "ETU-001", "SRV-2026-03-03-MIDI")
    # Alors : confirmation immédiate, réservation créée, exactement un ticket débité
    assert reponse.status_code == 201
    corps = reponse.json()
    assert corps["statut"] == "active"
    assert corps["idReservation"]
    assert corps["soldeTicketsApresReservation"] == 1
    assert depot.lire_etudiant("ETU-001").solde_tickets == 1
    assert depot.a_deja_reserve("ETU-001", "SRV-2026-03-03-MIDI")


def test_critere_2_solde_nul_refus_sans_reservation_ni_solde_negatif(client, depot):
    # Étant donné : ETU-004 a une carte avec un solde nul
    # Quand : l'étudiant tente de réserver
    reponse = reserver(client, "ETU-004", "SRV-2026-03-03-MIDI")
    # Alors : refus, aucune réservation créée, solde toujours à 0
    assert reponse.status_code == 400
    assert reponse.json()["code"] == "TICKET_INSUFFISANT"
    assert depot.nombre_reservations("ETU-004") == 0
    assert depot.lire_etudiant("ETU-004").solde_tickets == 0


def test_critere_3_une_seule_reservation_par_service(client, depot):
    # Étant donné : ETU-001 vient de réserver le déjeuner du mardi 3 mars
    assert reserver(client, "ETU-001", "SRV-2026-03-03-MIDI").status_code == 201
    # Quand : il tente d'obtenir une deuxième réservation pour ce service
    reponse = reserver(client, "ETU-001", "SRV-2026-03-03-MIDI")
    # Alors : la demande est refusée, et le second ticket n'est pas débité
    assert reponse.status_code == 400
    assert "RM-05" in reponse.json()["message"]
    assert depot.nombre_reservations("ETU-001") == 1
    assert depot.lire_etudiant("ETU-001").solde_tickets == 1


def test_critere_4_jour_sans_service_ou_hors_fenetre_refuse_sans_debit(client, depot):
    # Étant donné : une date hors jours de service (dîner du samedi 7 mars)
    #               ou au-delà des sept jours autorisés (déjeuner du mardi 10 mars)
    # Quand : l'étudiant réserve
    hors_jours = reserver(client, "ETU-001", "SRV-2026-03-07-SOIR")
    hors_fenetre = reserver(client, "ETU-001", "SRV-2026-03-10-MIDI")
    # Alors : les deux demandes sont refusées, sans débit
    assert hors_jours.status_code == 400 and "RM-10" in hors_jours.json()["message"]
    assert hors_fenetre.status_code == 400 and "RM-11" in hors_fenetre.json()["message"]
    assert depot.lire_etudiant("ETU-001").solde_tickets == 2
    assert depot.nombre_reservations("ETU-001") == 0


def test_critere_5_capacite_atteinte_dejeuner_et_diner(client, depot):
    # Étant donné : un déjeuner avec 800 réservations et un dîner avec 300 réservations
    remplir(depot, "SRV-2026-03-04-MIDI", 800)
    remplir(depot, "SRV-2026-03-02-SOIR", 300)
    # Quand : une nouvelle réservation est demandée
    dejeuner = reserver(client, "ETU-001", "SRV-2026-03-04-MIDI")
    diner = reserver(client, "ETU-002", "SRV-2026-03-02-SOIR")
    # Alors : elle est refusée pour capacité atteinte
    for reponse in (dejeuner, diner):
        assert reponse.status_code == 400
        assert reponse.json()["code"] == "SERVICE_COMPLET"
    assert depot.compter_reservations("SRV-2026-03-04-MIDI") == (0, 800)


def test_critere_6_dejeuner_ferme_la_veille_a_18h_precises(client, horloge):
    # Étant donné : nous sommes le lundi 2 mars à 18h00 précises
    horloge.maintenant = datetime.datetime(2026, 3, 2, 18, 0)
    # Quand : un étudiant réserve le déjeuner du lendemain
    reponse = reserver(client, "ETU-001", "SRV-2026-03-03-MIDI")
    # Alors : la demande est refusée, le délai est expiré
    assert reponse.status_code == 400
    assert reponse.json()["code"] == "RESERVATION_FERMEE"
    assert "RM-13" in reponse.json()["message"]


def test_critere_7_diner_ferme_le_jour_meme_a_10h_precises(client, horloge):
    # Étant donné : nous sommes le mardi 3 mars à 10h00 précises
    horloge.maintenant = datetime.datetime(2026, 3, 3, 10, 0)
    # Quand : un étudiant réserve le dîner du même jour
    reponse = reserver(client, "ETU-001", "SRV-2026-03-03-SOIR")
    # Alors : la demande est refusée
    assert reponse.status_code == 400
    assert "RM-14" in reponse.json()["message"]


def test_critere_8_quota_non_residents_avant_liberation(client, depot, horloge):
    # Étant donné : un dîner avant la libération des places résidents, 200 places générales occupées
    horloge.maintenant = datetime.datetime(2026, 3, 2, 17, 0)
    remplir(depot, "SRV-2026-03-03-SOIR", 200)
    # Quand : un non-résident réserve, puis un résident
    non_resident = reserver(client, "ETU-001", "SRV-2026-03-03-SOIR")
    resident = reserver(client, "ETU-002", "SRV-2026-03-03-SOIR")
    # Alors : le non-résident est refusé ; le résident obtient une place gardée
    assert non_resident.status_code == 400
    assert "RM-15" in non_resident.json()["message"]
    assert resident.status_code == 201


def test_critere_9_places_gardees_ouvertes_a_tous_la_veille_a_18h(client, depot, horloge):
    # Étant donné : la veille à 18h00, 200 places générales prises, des places gardées encore libres
    horloge.maintenant = datetime.datetime(2026, 3, 2, 18, 0)
    remplir(depot, "SRV-2026-03-03-SOIR", 200)
    # Quand : un non-résident réserve
    reponse = reserver(client, "ETU-001", "SRV-2026-03-03-SOIR")
    # Alors : il obtient l'une de ces places…
    assert reponse.status_code == 201
    # … sous réserve du plafond de 300
    remplir(depot, "SRV-2026-03-03-SOIR", 99, residents=True)
    assert depot.compter_reservations("SRV-2026-03-03-SOIR") == (99, 201)
    complet = reserver(client, "ETU-003", "SRV-2026-03-03-SOIR")
    assert complet.status_code == 400
    assert "RM-12" in complet.json()["message"]


def test_critere_10_suspension_de_14_jours_apres_3_absences(client, horloge):
    # Étant donné : ETU-005 a eu sa 3e absence du mois le 5 mars (conftest.py)
    # Quand : il réserve avant le 19 mars (le mercredi 18 mars, pour le dîner du jour)
    horloge.maintenant = datetime.datetime(2026, 3, 18, 9, 0)
    avant = reserver(client, "ETU-005", "SRV-2026-03-18-SOIR")
    # Alors : la demande est refusée
    assert avant.status_code == 400
    assert avant.json()["code"] == "ETUDIANT_SUSPENDU"
    # Et à partir du 19 mars, elle est recevable
    horloge.maintenant = datetime.datetime(2026, 3, 19, 0, 0)
    apres = reserver(client, "ETU-005", "SRV-2026-03-19-SOIR")
    assert apres.status_code == 201


def test_critere_11_gestionnaire_apres_cloture_avec_et_sans_ticket(client, depot, horloge):
    # Étant donné : le gestionnaire réserve pour un étudiant après la clôture du déjeuner (lundi 19h00)
    horloge.maintenant = datetime.datetime(2026, 3, 2, 19, 0)
    # Quand : la carte dispose d'un ticket et capacité et quotas sont respectés
    avec_ticket = reserver(client, "ETU-001", "SRV-2026-03-03-MIDI", role="gestionnaire")
    # Alors : la réservation est confirmée
    assert avec_ticket.status_code == 201
    assert depot.lire_etudiant("ETU-001").solde_tickets == 1
    # Sans ticket, elle est refusée
    sans_ticket = reserver(client, "ETU-004", "SRV-2026-03-03-MIDI", role="gestionnaire")
    assert sans_ticket.status_code == 400
    assert sans_ticket.json()["code"] == "TICKET_INSUFFISANT"
    # Et un étudiant, lui, ne passe pas la clôture (la dérogation est réservée au gestionnaire)
    etudiant = reserver(client, "ETU-002", "SRV-2026-03-03-MIDI")
    assert etudiant.status_code == 400
    assert "RM-13" in etudiant.json()["message"]