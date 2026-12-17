# Restaurant universitaire — Réservation des repas

Projet de Génie Logiciel — Sujet 8  
Équipe : Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar.

## Organisation du dépôt

- `responses.md` : réponses officielles du client (R1 à R13).
- `tp/TP1-cadrage.md` : cadrage du projet (TP1).
- `docs/questions-client.md` : questions adressées au client.
- `docs/exigences.md` : exigences et règles métier (TP2).
- `docs/backlog.md` : Product Backlog et priorités (TP2).
- `docs/stories/` : 13 User Stories, dont US-13 reportée hors du périmètre actuel (TP2).
- `docs/modeles/` : modèles UML et diagrammes de séquence (TP3).
- `docs/api/openapi.yaml` : contrat d’API pour US-01, US-05 et US-09 (TP3).
- `app/` : le code de US-01, en couches (TP4) :
  - `main.py` : API, la route `POST /reservations` du contrat ;
  - `service.py` : Service, les règles de US-01 dans l'ordre du diagramme de séquence ;
  - `depot.py` : Dépôt, lit et enregistre dans la base SQLite ;
  - `modeles.py` : les classes du modèle du domaine et les schémas du contrat.
- `tests/` : les tests automatisés (pytest) :
  - `test_us01_exemples.py` : un test par exemple de US-01 (23 exemples, deux tests chacun : Service et API) ;
  - `test_us01_criteres.py` : un test par critère d'acceptation de US-01 (11 critères).
- `.github/workflows/tests.yml` : l'intégration continue, qui lance les tests à chaque envoi.

## Lancer les tests et l'application

1. Installer les bibliothèques : `pip install -r requirements.txt`
2. Lancer les tests : `pytest`
3. Essayer l'application : `uvicorn app.main:app --reload`, puis ouvrir http://127.0.0.1:8000/docs  
   Étudiants de démonstration : `ETU-042` (2 tickets), `ETU-007` (résident, 5 tickets), `ETU-000` (0 ticket).

## Choix de conception (TP4)

- Un service est désigné par `SRV-AAAA-MM-JJ-MIDI` (déjeuner) ou `SRV-AAAA-MM-JJ-SOIR` (dîner), comme dans le contrat.
- Le rôle est envoyé dans l'en-tête `X-Role` (`etudiant` par défaut, ou `gestionnaire` pour RM-19), en attendant que le client précise l'authentification.
- La suspension (RM-22) est calculée à partir des absences enregistrées : 3e absence d'un même mois civil, puis 14 jours.
- Avant la libération des places (veille 18h00), les résidents occupent d'abord leurs 100 places gardées ; au-delà, ils prennent des places générales (RM-15).
- Chaque refus renvoie 400 avec un `code` et un `message` qui cite la règle, par exemple `(RM-04)`.

## Avancement

| Story | État |
|-------|------|
| US-01 Réserver un repas | Codée et testée (23 exemples, 11 critères) |