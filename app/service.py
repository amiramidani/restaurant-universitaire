"""Couche Service : applique les règles métier de US-01 « Réserver un repas ».
Les vérifications suivent l'ordre du diagramme de séquence
(docs/modeles/sequence-reserver.drawio.png). Les règles sont dans docs/exigences.md."""
import datetime

CAPACITE = {"dejeuner": 800, "diner": 300}           # RM-12
PLACES_RESIDENTS = 100                                # RM-15 : places du dîner gardées aux résidents
FENETRE_JOURS = 7                                     # RM-11
DUREE_SUSPENSION = datetime.timedelta(days=14)        # RM-22
JOURS_DU_SERVICE = {"dejeuner": range(0, 6),          # RM-10 : lundi (0) … samedi (5)
                    "diner": range(0, 5)}             #         lundi (0) … vendredi (4)


class RegleNonRespectee(Exception):
    """Une règle métier refuse la demande : code HTTP 400.
    Le message cite la règle, par exemple « (RM-04) »."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message


def cloture(service):
    """L'heure où la réservation du service ferme (RM-13, RM-14)."""
    if service.type == "dejeuner":   # la veille à 18h00 précises
        veille = service.date_service - datetime.timedelta(days=1)
        return datetime.datetime.combine(veille, datetime.time(18, 0))
    return datetime.datetime.combine(service.date_service, datetime.time(10, 0))  # le jour même à 10h00


def liberation_places_residents(service):
    """L'heure où les places gardées aux résidents s'ouvrent à tous : la veille à 18h00 (RM-16)."""
    veille = service.date_service - datetime.timedelta(days=1)
    return datetime.datetime.combine(veille, datetime.time(18, 0))


def fin_suspension(absences, aujourd_hui):
    """La date à partir de laquelle l'étudiant peut de nouveau réserver, s'il est suspendu
    aujourd'hui ; None sinon (RM-22). La suspension commence à la 3e absence d'un même
    mois civil et dure 14 jours : 3e absence le 5 mars, réservation possible le 19 mars."""
    par_mois = {}
    for jour in sorted(absences):
        par_mois.setdefault((jour.year, jour.month), []).append(jour)
    for jours in par_mois.values():
        if len(jours) >= 3:
            debut = jours[2]
            fin = debut + DUREE_SUSPENSION
            if debut <= aujourd_hui < fin:
                return fin
    return None


class ServiceReservation:
    def __init__(self, depot, horloge=datetime.datetime.now):
        self.depot = depot
        self.horloge = horloge  # l'heure actuelle ; les tests la fixent

    def demander_reservation(self, demande, role="etudiant"):
        """US-01 — plan : docs/modeles/sequence-reserver.drawio.png"""
        maintenant = self.horloge()
        gestionnaire = role == "gestionnaire"  # RM-19 : dérogation à la clôture et à la suspension

        # 1. Lire l'étudiant et sa carte. Vérifier carte, ticket et suspension.
        etudiant = self.depot.lire_etudiant(demande.idEtudiant)
        if etudiant is None or etudiant.numero_carte is None:
            raise RegleNonRespectee(
                "ETUDIANT_NON_ELIGIBLE",
                "Seuls les étudiants titulaires d'une carte du restaurant peuvent réserver (RM-01).")
        if etudiant.solde_tickets < 1:
            raise RegleNonRespectee(
                "TICKET_INSUFFISANT",
                "La réservation nécessite au moins un ticket disponible (RM-04).")
        fin = fin_suspension(self.depot.lire_absences(etudiant.id_etudiant), maintenant.date())
        if fin is not None and not gestionnaire:
            raise RegleNonRespectee(
                "ETUDIANT_SUSPENDU",
                f"Après 3 absences dans le mois, la réservation est suspendue jusqu'au "
                f"{fin.strftime('%d/%m/%Y')} (RM-22).")

        # 2. Charger le service. Vérifier date, service et clôture.
        service = self.depot.lire_service(demande.idService)
        if service is None:
            raise RegleNonRespectee(
                "SERVICE_INVALIDE",
                f"Le service {demande.idService} n'existe pas (attendu : SRV-AAAA-MM-JJ-MIDI ou -SOIR).")
        if service.date_service.weekday() not in JOURS_DU_SERVICE[service.type]:
            raise RegleNonRespectee(
                "SERVICE_NON_PROPOSE",
                "Le déjeuner est servi du lundi au samedi, le dîner du lundi au vendredi (RM-10).")
        ecart = (service.date_service - maintenant.date()).days
        if ecart < 0 or ecart > FENETRE_JOURS:
            raise RegleNonRespectee(
                "HORS_FENETRE",
                "On réserve un service à venir, au plus 7 jours à l'avance (RM-11).")
        if maintenant >= cloture(service) and not gestionnaire:
            regle = "RM-13" if service.type == "dejeuner" else "RM-14"
            raise RegleNonRespectee(
                "RESERVATION_FERMEE",
                f"Les réservations de ce service sont fermées depuis le "
                f"{cloture(service).strftime('%d/%m/%Y à %Hh%M')} ({regle}).")

        # 3. Vérifier doublon, quota des résidents et capacité.
        if self.depot.a_deja_reserve(etudiant.id_etudiant, service.id_service):
            raise RegleNonRespectee(
                "DEJA_RESERVE",
                "Vous avez déjà une réservation pour ce service (RM-05).")
        residents, non_residents = self.depot.compter_reservations(service.id_service)
        if (service.type == "diner" and not etudiant.resident_cite
                and maintenant < liberation_places_residents(service)):
            # Les résidents occupent d'abord leurs 100 places gardées.
            places_generales_prises = non_residents + max(0, residents - PLACES_RESIDENTS)
            if places_generales_prises >= CAPACITE["diner"] - PLACES_RESIDENTS:
                raise RegleNonRespectee(
                    "QUOTA_NON_RESIDENTS",
                    "Les 200 places ouvertes aux non-résidents sont prises ; les 100 autres "
                    "restent gardées aux résidents jusqu'à la veille à 18h00 (RM-15).")
        if residents + non_residents >= CAPACITE[service.type]:
            raise RegleNonRespectee(
                "SERVICE_COMPLET",
                f"La capacité du service est atteinte ({CAPACITE[service.type]} réservations) (RM-12).")

        # 4. Créer la réservation et débiter 1 ticket, en une seule opération (RM-03).
        id_reservation, solde = self.depot.creer_reservation_et_debiter(etudiant, service, maintenant)
        return {"idReservation": id_reservation, "idEtudiant": etudiant.id_etudiant,
                "idService": service.id_service, "statut": "active",
                "soldeTicketsApresReservation": solde}