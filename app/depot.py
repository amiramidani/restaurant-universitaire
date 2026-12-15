import datetime
import re
import sqlite3

from app.modeles import Etudiant, ServiceRepas

# Un identifiant de service : SRV-2026-03-03-MIDI (déjeuner) ou SRV-2026-03-03-SOIR (dîner)
ID_SERVICE = re.compile(r"^SRV-(\d{4}-\d{2}-\d{2})-(MIDI|SOIR)$")


class Depot:
    def __init__(self, fichier=":memory:"):
        self.base = sqlite3.connect(fichier, check_same_thread=False)
        self.base.row_factory = sqlite3.Row
        self.base.executescript("""
            CREATE TABLE IF NOT EXISTS etudiant (
                id_etudiant TEXT PRIMARY KEY, numero_carte TEXT UNIQUE,
                solde_tickets INTEGER NOT NULL CHECK (solde_tickets >= 0),
                resident_cite INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS reservation (
                id INTEGER PRIMARY KEY, id_etudiant TEXT REFERENCES etudiant(id_etudiant),
                id_service TEXT, date_service TEXT, statut TEXT, creee_le TEXT);
            CREATE TABLE IF NOT EXISTS mouvement_ticket (
                id INTEGER PRIMARY KEY, numero_carte TEXT, horodatage TEXT,
                quantite INTEGER, motif TEXT);
        """)

    # --- Étudiants et cartes ---------------------------------------------

    def ajouter_etudiant(self, etudiant):
        self.ajouter_etudiants([etudiant])

    def ajouter_etudiants(self, etudiants):
        self.base.executemany(
            "INSERT INTO etudiant VALUES (?, ?, ?, ?)",
            [(e.id_etudiant, e.numero_carte, e.solde_tickets, e.resident_cite) for e in etudiants])
        self.base.commit()

    def lire_etudiant(self, id_etudiant):
        """L'étudiant et sa carte, ou None s'il est inconnu."""
        ligne = self.base.execute(
            "SELECT * FROM etudiant WHERE id_etudiant = ?", (id_etudiant,)).fetchone()
        if ligne is None:
            return None
        return Etudiant(id_etudiant=ligne["id_etudiant"], numero_carte=ligne["numero_carte"],
                        solde_tickets=ligne["solde_tickets"], resident_cite=bool(ligne["resident_cite"]))

    def lire_absences(self, id_etudiant):
        """Les dates des services réservés mais non pris par l'étudiant."""
        lignes = self.base.execute(
            "SELECT date_service FROM reservation WHERE id_etudiant = ? AND statut = 'absente' "
            "ORDER BY date_service", (id_etudiant,)).fetchall()
        return [datetime.date.fromisoformat(l["date_service"]) for l in lignes]

    # --- Services et réservations ---------------------------------------

    def lire_service(self, id_service):
        """Le service désigné par son identifiant, ou None si l'identifiant est mal écrit."""
        trouve = ID_SERVICE.match(id_service)
        if trouve is None:
            return None
        try:
            date_service = datetime.date.fromisoformat(trouve.group(1))
        except ValueError:  # par exemple SRV-2026-02-30-MIDI
            return None
        type_service = "dejeuner" if trouve.group(2) == "MIDI" else "diner"
        return ServiceRepas(id_service=id_service, date_service=date_service, type=type_service)

    def compter_reservations(self, id_service):
        """Les réservations non annulées du service : (résidents, non-résidents)."""
        lignes = self.base.execute(
            "SELECT e.resident_cite AS resident, COUNT(*) AS nombre FROM reservation r "
            "JOIN etudiant e ON e.id_etudiant = r.id_etudiant "
            "WHERE r.id_service = ? AND r.statut != 'annulee' GROUP BY e.resident_cite",
            (id_service,)).fetchall()
        nombres = {bool(l["resident"]): l["nombre"] for l in lignes}
        return nombres.get(True, 0), nombres.get(False, 0)

    def a_deja_reserve(self, id_etudiant, id_service):
        """Vrai si l'étudiant a déjà une réservation non annulée pour ce service."""
        ligne = self.base.execute(
            "SELECT 1 FROM reservation WHERE id_etudiant = ? AND id_service = ? AND statut != 'annulee'",
            (id_etudiant, id_service)).fetchone()
        return ligne is not None

    def creer_reservation_et_debiter(self, etudiant, service, maintenant):
        """Crée la réservation et débite 1 ticket, dans une seule transaction (atomique).
        Renvoie (identifiant de la réservation, nouveau solde)."""
        with self.base:  # tout est enregistré, ou rien
            curseur = self.base.execute(
                "INSERT INTO reservation (id_etudiant, id_service, date_service, statut, creee_le) "
                "VALUES (?, ?, ?, 'active', ?)",
                (etudiant.id_etudiant, service.id_service, service.date_service.isoformat(),
                 maintenant.isoformat()))
            self.base.execute(
                "UPDATE etudiant SET solde_tickets = solde_tickets - 1 WHERE id_etudiant = ?",
                (etudiant.id_etudiant,))
            self.base.execute(
                "INSERT INTO mouvement_ticket (numero_carte, horodatage, quantite, motif) "
                "VALUES (?, ?, -1, 'débit')", (etudiant.numero_carte, maintenant.isoformat()))
        solde = self.lire_etudiant(etudiant.id_etudiant).solde_tickets
        return f"RES-{curseur.lastrowid}", solde

    def ajouter_reservation(self, id_etudiant, id_service, statut="active"):
        """Enregistre une réservation existante (données de départ), sans débit."""
        self.ajouter_reservations([(id_etudiant, id_service, statut)])

    def ajouter_reservations(self, reservations):
        lignes = []
        for id_etudiant, id_service, statut in reservations:
            date_service = self.lire_service(id_service).date_service.isoformat()
            lignes.append((id_etudiant, id_service, date_service, statut))
        self.base.executemany(
            "INSERT INTO reservation (id_etudiant, id_service, date_service, statut) VALUES (?, ?, ?, ?)",
            lignes)
        self.base.commit()

    def nombre_reservations(self, id_etudiant):
        """Le nombre de réservations non annulées de l'étudiant (pour les vérifications)."""
        return self.base.execute(
            "SELECT COUNT(*) FROM reservation WHERE id_etudiant = ? AND statut != 'annulee'",
            (id_etudiant,)).fetchone()[0]