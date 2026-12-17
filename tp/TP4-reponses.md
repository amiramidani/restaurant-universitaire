# TP4 — De la story au code testé : nos réponses

**Sujet 8 — Restaurant universitaire** · Story : US-01 « Réserver un repas »
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

## Q1 — Lire un exemple (exemple 2 : solde à 0)

**a)**
- **Étant donné** : la fixture `depot` de `tests/conftest.py` (ETU-004 a une carte avec 0 ticket) et l'horloge fixée au lundi 2 mars 2026 à 09h00.
- **Quand** : ETU-004 demande le déjeuner du mardi 3 mars.
- **Alors** : la demande est refusée, le message cite RM-04 et l'API répond 400.

**b)** `test_regle` vérifie la décision du Service, sans HTTP : bon refus, pour la bonne règle. `test_contrat` vérifie ce que reçoit vraiment l'étudiant : le code HTTP et le message. Une règle peut être juste dans le Service et mal traduite par l'API.

## Q2 — Un test par exemple

**a) et b)** Les 23 exemples de la story sont dans le tableau `EXEMPLES` de `tests/test_us01_exemples.py`. Chacun a deux tests, soit 46 tests. L'heure, le rôle et les places déjà prises font partie du tableau.

**c)** Au commit « un test par exemple », les règles n'étaient pas toutes codées : 26 tests échouaient et 20 passaient.

| Étape (commit) | Tests en échec | Tests réussis |
|---|---:|---:|
| Un test par exemple (RM-01 seule codée) | 26 | 20 |
| RM-04 et RM-22 | 20 | 26 |
| RM-10, RM-11, RM-13, RM-14 | 10 | 36 |
| RM-05, RM-15, RM-12 | 0 | 46 |
| Un test par critère d'acceptation | 0 | 57 |

## Q3 — Les règles

Elles sont dans `app/service.py`, dans l'ordre du diagramme de séquence :

1. Étudiant et carte : RM-01, RM-04, RM-22
2. Service, date et clôture : RM-10, RM-11, RM-13, RM-14
3. Doublon, quota des résidents, capacité : RM-05, RM-15, RM-12
4. Création de la réservation et débit d'un ticket en une seule transaction : RM-03

Chaque refus lève `RegleNonRespectee` et donne un code **400**, comme dans la story et le contrat d'API. Le `code` (par exemple `TICKET_INSUFFISANT`) permet de distinguer les refus.

**Les tests ne voient pas tout.** Nous avons modifié le code exprès, puis relancé les 57 tests. Ils passent encore si :
- on accepte un service déjà passé ;
- un résident au-delà des 100 places gardées ne compte pas dans les places générales ;
- la suspension tombe dès 2 absences au lieu de 3 ;
- les absences de mois différents sont additionnées.

Ces cas méritent des tests aux limites en plus.

## Q4 — Les limites

Notre story n'a pas de chevauchement de créneaux. La question équivalente porte sur les instants limites.

| Limite | Règle | Comparaison dans le code |
|---|---|---|
| 18h00 pile la veille : déjeuner fermé | RM-13 | `maintenant >= cloture(service)` |
| 10h00 pile le jour même : dîner fermé | RM-14 | `maintenant >= cloture(service)` |
| 7 jours accepté, 8 jours refusé | RM-11 | `ecart > 7` |
| Suspension du 5 mars : réservation possible le 19 | RM-22 | `debut <= aujourd_hui < fin` |

Avec `>` au lieu de `>=`, un étudiant pourrait réserver à 18h00 pile. Les exemples 12 et 13 (17h59 et 18h00) détectent cette erreur.

## Q5 — Le test du critère 1

`test_critere_1_reservation_confirmee_et_un_ticket_debite`, dans `tests/test_us01_criteres.py` :
- **Étant donné** : ETU-001 a 2 tickets et le déjeuner du 3 mars est ouvert.
- **Quand** : `POST /reservations`.
- **Alors** : code 201, statut `active`, solde à 1, et la réservation existe dans la base.

Les 11 critères de la story ont chacun leur test.

## Q6 — L'intégration continue

**a)** Le workflow `.github/workflows/tests.yml` se lance à chaque envoi (`on: push`), sur toutes les branches. GitHub utilise une machine neuve : il faut y installer Python 3.12 et les bibliothèques de `requirements.txt`, puis lancer `pytest`.

**b)** D'après le tableau de la Q2, les états du code avant « RM-05, RM-15, RM-12 » sont rouges, les suivants sont verts. GitHub lance le workflow une fois par envoi, sur le dernier commit envoyé : l'onglet Actions peut donc montrer moins de lancements que de commits.

**c)** Avec le workflow, une erreur apparaît en rouge sur la pull request avant la fusion. Sans lui, elle pourrait arriver dans `main` sans que personne la voie.

## Q7 — La pull request

**a)** Les 11 critères sont cochés ; chacun a son test dans `tests/test_us01_criteres.py`.

**b)** Description de la pull request :
- **Story :** `docs/stories/US-01-reserver-un-repas.md`
- **Ce qui change :** `POST /reservations`, les règles de US-01 dans le Service, 46 tests d'exemples et 11 tests de critères, intégration continue.
- **Definition of Done :** chaque exemple et critère a son test ; les tests passent ; chaque refus renvoie 400 et cite la règle ; les vérifications suivent le diagramme de séquence ; les critères testés sont cochés.
