"""Couche Service : applique les règles métier de US-01 « Réserver un repas ».
Les vérifications suivent l'ordre du diagramme de séquence
(docs/modeles/sequence-reserver.drawio.png). Les règles sont dans docs/exigences.md."""
import datetime

DUREE_SUSPENSION = datetime.timedelta(days=14)        # RM-22


class RegleNonRespectee(Exception):
    """Une règle métier refuse la demande : code HTTP 400.
    Le message cite la règle, par exemple « (RM-04) »."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message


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
        # À FAIRE : RM-10, RM-11, RM-13 et RM-14

        # 3. Vérifier doublon, quota des résidents et capacité.
        # À FAIRE : RM-05, RM-15 et RM-12

        # 4. Créer la réservation et débiter 1 ticket, en une seule opération (RM-03).
        id_reservation, solde = self.depot.creer_reservation_et_debiter(etudiant, service, maintenant)
        return {"idReservation": id_reservation, "idEtudiant": etudiant.id_etudiant,
                "idService": service.id_service, "statut": "active",
                "soldeTicketsApresReservation": solde}