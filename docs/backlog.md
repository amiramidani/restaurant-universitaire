# Product Backlog — Restaurant universitaire

**Projet :** Sujet 8 — Réservation des repas  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar  
**Référence :** `docs/exigences.md`, `responses.md` (R1–R13)

## 1. Backlog priorisé

Priorités : **Must** (indispensable), **Should** (important), **Could** (utile), **Won’t** (reporté hors V1).  
Une story est **prête** si sa priorité est définie, si elle a au moins deux critères d’acceptation et si aucune question ouverte ne bloque le début de sa réalisation.

| ID | Story | Rôle | Exigences principales | Priorité | Prêt ? | Justification |
|---|---|---|---|---|---|---|
| US-01 | Réserver un repas | Étudiant | REQ-F-01 ; RM-01, RM-03 à RM-05, RM-10 à RM-16, RM-22 | **Must** | Oui | Fonction principale de R12 ; 23 exemples et 11 critères ; les autres questions ne bloquent pas la réservation ordinaire. |
| US-02 | Annuler une réservation | Étudiant | REQ-F-08 ; RM-07 à RM-09 | **Should** | Oui | Restitution du ticket avant clôture (R3). |
| US-03 | Créditer des tickets | Caissier | REQ-F-06 ; RM-02 | **Must** | Oui | Sans ticket, aucune réservation n’est possible (R2, R4). |
| US-04 | Consulter le solde et l’historique | Caissier | REQ-F-07 ; R6 | **Should** | Oui | Fonction prévue par le client ; détails d’affichage affinables. |
| US-05 | Enregistrer un repas pris | Caissier | REQ-F-02 ; RM-06, RM-21 | **Must** | Oui | Nécessaire au contrôle et aux statistiques d’absence (R2, R10). |
| US-06 | Corriger une absence erronée | Caissier | REQ-F-09 ; RM-18, RM-22 | **Should** | Non | L’effet d’une correction sur une suspension active n’a pas été tranché (R8–R9). |
| US-07 | Saisir un menu | Chef | REQ-F-03 ; RM-17 | **Should** | Oui | Saisie avant la veille à 18 h (R6). |
| US-08 | Modifier un menu | Chef | REQ-F-03 ; RM-17 | **Could** | Oui | Utile mais moins prioritaire que la réservation et l’entrée ; aucune suppression autorisée (R6). |
| US-09 | Consulter les réservations à venir | Chef | REQ-F-04 ; RM-20 | **Must** | Oui | Permet d’estimer les quantités à préparer (R10, R12). |
| US-10 | Consulter les indicateurs par service | Gestionnaire | REQ-F-05 ; RM-23 | **Must** | Non | Définir le résultat si aucune réservation n’existe (R10). |
| US-11 | Consulter le taux hebdomadaire | Gestionnaire | REQ-F-05 ; RM-24 | **Should** | Non | Définir la semaine et la division par zéro (R10). |
| US-12 | Réserver avec dérogation | Gestionnaire | REQ-F-10 ; RM-19 | **Should** | Oui | Dérogation limitée aux horaires et à la suspension (R9). |
| US-13 | Choisir un menu végétarien | Étudiant | R13 | **Won’t** | Non | Explicitement exclu de la première version (R13). |

**Vérification des seuils :** 13 stories au total dont **5 Must** (moins de la moitié), 12 stories pour la V1 couvrant les quatre rôles ; la story principale US-01 contient au moins 12 exemples et 5 critères d’acceptation.

## 2. Couverture des besoins

| Rôle / besoin | Stories |
|---|---|
| Étudiant : réserver, annuler | US-01, US-02 |
| Caissier : tickets, solde, entrée, correction | US-03 à US-06 |
| Chef : menus et prévisions | US-07 à US-09 |
| Gestionnaire : indicateurs et dérogation | US-10 à US-12 |
| Fonctionnalité reportée | US-13 (Won’t) |

### Éléments transversaux non représentés par une story d’interface

- **REQ-F-11 / RM-25 :** l’exploitation des données étudiants/cartes/résidents importées est une condition préalable ou une tâche technique d’intégration. Le client ne décrit pas d’utilisateur devant déclencher cet import dans l’application ; aucun acteur d’interface n’a été inventé.
- **REQ-F-12 :** les autorisations par rôle s’appliquent transversalement aux User Stories et à leurs critères d’acceptation ; elles ne constituent pas une action métier supplémentaire.
- **REQ-NF-01 / REQ-NF-02 :** accessibilité sur téléphone et simplicité d’utilisation concernent l’ensemble du produit. Les critères chiffrés d’ergonomie restent à préciser avec le client.
- **R8 / RM-22 :** la suspension automatique au troisième repas réservé mais non pris est une règle appliquée lors du traitement des absences et vérifiée à la réservation (US-01, US-05, US-06), pas une action volontaire d’un acteur.

## 3. Questions ouvertes à reprendre avec le client

1. Correction d’une absence : une suspension erronée doit-elle être levée automatiquement ? (bloque US-06 dans tous ses cas)
2. Indicateurs : quelle valeur pour un taux sans réservation ? (bloque les cas correspondants de US-10 et US-11)
3. Définition d’une semaine pour les statistiques : période lundi–dimanche ou autre ? (US-11)
4. Détail du format et de la fréquence des imports depuis la scolarité et la cité universitaire (REQ-F-11).
5. Critères mesurables de simplicité d’utilisation et mécanisme d’identification des rôles (REQ-NF-02, REQ-F-12).

## 4. Orientation TP3

Pour le TP3, trois stories **Must ou Should** sont retenues : **US-01** (`POST /reservations`, création), **US-05** (`POST /passages`, enregistrement de la prise du repas) et **US-09** (`GET /services/{id}/reservations`, consultation). Ces routes sont des choix de conception proposés à vérifier dans `docs/api/openapi.yaml`, et non des décisions explicites du client.
