
import datetime


class RegleNonRespectee(Exception):
    """Une règle métier refuse la demande : code HTTP 400.
    Le message cite la règle, par exemple « (RM-04) »."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message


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
        # À FAIRE : RM-04 et RM-22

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