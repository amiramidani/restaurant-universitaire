# Exigences v2 — Restaurant universitaire : réservation des repas

**Projet :** Sujet 8 — Restaurant universitaire  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar  
**Livrable :** TP2 — Exigences v2

## 1. Sources et conventions

- **Demande initiale / TP1 :** besoins du restaurant et exigences v1 décrites dans `tp/TP1-cadrage.md`.
- **R1 à R13 :** réponses numérotées du gestionnaire dans `responses.md`, à la racine du dépôt.
- **Conventions :** `REQ-F` désigne une exigence fonctionnelle, `REQ-NF` une exigence non fonctionnelle et `RM` une règle métier. Les statuts sont indiqués dans les tableaux.

## 2. Exigences fonctionnelles — version 2

| ID | Exigence v2 | Évolution / source |
|---|---|---|
| **REQ-F-01** | Le système doit permettre à un étudiant titulaire d'une carte du restaurant de réserver un déjeuner ou un dîner éligible ; la confirmation de la réservation est immédiate. | **Modifiée — R1, R2, R4, R5** (précise l'acteur et le service) |
| **REQ-F-02** | Le système doit permettre au caissier de contrôler à l'entrée, par lecture de la carte, qu'un repas a été réservé et de l'enregistrer comme « pris ». | **Modifiée — R2, R9** (précise « contrôler l'entrée ») |
| **REQ-F-03** | Le système doit permettre au chef de cuisine de saisir le menu d'un service et de le modifier dans les délais autorisés. | **Modifiée — R6, R9** (précise « gérer les menus ») |
| **REQ-F-04** | Le système doit permettre au chef de cuisine de consulter le nombre de réservations à venir pour chaque service. | **Modifiée — R10** (précise les informations visibles par le chef) |
| **REQ-F-05** | Le système doit permettre au gestionnaire de consulter, pour chaque service passé et pour chaque semaine, les indicateurs de réservations, de repas pris et d'absences définis par le client. | **Modifiée — R10** (précise « suivre le gaspillage ») |
| **REQ-F-06** | Le système doit permettre au caissier de créditer sur une carte les tickets achetés à la caisse. | **Nouvelle — R2, R6, R9** |
| **REQ-F-07** | Le système doit permettre au caissier de consulter le solde de tickets et l'historique d'une carte. | **Nouvelle — R6** |
| **REQ-F-08** | Le système doit permettre à un étudiant d'annuler sa propre réservation tant que les réservations du service restent ouvertes. | **Nouvelle — R3, R9** |
| **REQ-F-09** | Le système doit permettre au caissier de retirer, le jour même, une absence enregistrée à tort à la suite d'une mauvaise lecture de carte. | **Nouvelle — R9** |
| **REQ-F-10** | Le système doit permettre au gestionnaire de réserver pour un étudiant après l'heure limite ou pendant une suspension, en respectant toutes les autres règles applicables. | **Nouvelle — R9** |
| **REQ-F-11** | Le système doit exploiter les étudiants et leurs cartes importés depuis la scolarité, ainsi que la liste des résidents importée depuis la cité universitaire. | **Nouvelle — R12** (le mécanisme d'import reste à préciser) |
| **REQ-F-12** | Le système doit limiter les actions aux rôles autorisés : étudiant, caissier, chef de cuisine et gestionnaire, selon leurs responsabilités. | **Nouvelle — R9, R10** (mécanisme d'authentification non spécifié) |

## 3. Exigences non fonctionnelles — version 2

| ID | Exigence v2 | Évolution / source |
|---|---|---|
| **REQ-NF-01** | L'application doit être accessible depuis un téléphone. | **Inchangée — demande initiale / TP1** |
| **REQ-NF-02** | L'application doit être simple à utiliser. Les indicateurs et seuils d'ergonomie restent à faire valider par le client. | **Inchangée — demande initiale / TP1 ; critères à préciser** |

## 4. Règles métier — version 2

### 4.1. Cartes, tickets et réservation

- **RM-01** — Les réservations dans l'application concernent uniquement les étudiants titulaires d'une carte du restaurant (éventuellement via le gestionnaire agissant en leur nom, voir RM-19). Personnel et invités paient à la caisse, hors application. *(R1, R9)*
- **RM-02** — Les tickets sont achetés à la caisse et ajoutés au solde de la carte. *(R2)*
- **RM-03** — Toute réservation acceptée est confirmée immédiatement et débite aussitôt **un ticket** de la carte. *(R2)*
- **RM-04** — Le solde d'une carte ne peut jamais devenir négatif ; une réservation sans ticket disponible est refusée. *(R4)*
- **RM-05** — Un étudiant ne peut avoir **qu'une réservation par service** ; il peut réserver déjeuner et dîner le même jour. *(R4)*
- **RM-06** — À l'entrée, la lecture de la carte permet au caissier de marquer le repas réservé comme **« pris »**. *(R2)*
- **RM-07** — L'étudiant peut annuler sa propre réservation **tant que la réservation du service est ouverte** ; le ticket est alors recrédité. *(R3, R9)*
- **RM-08** — Après la clôture des réservations du service, l'annulation est interdite et le ticket d'une réservation non honorée n'est pas remboursé. *(R3)*
- **RM-09** — La modification directe d'une réservation n'existe pas : l'étudiant annule, si le délai le permet, puis réserve à nouveau. *(R3)*

### 4.2. Calendrier, limites et capacité

- **RM-10** — Le déjeuner est proposé du **lundi au samedi** ; le dîner du **lundi au vendredi**. *(R5)*
- **RM-11** — Un service peut être réservé **au plus sept jours à l'avance**, jour de même nom la semaine suivante compris. *(R5)*
- **RM-12** — La capacité maximale est de **800 réservations par déjeuner** et **300 réservations par dîner**. Une réservation dépassant le plafond est refusée. *(R5)*
- **RM-13** — La réservation d'un déjeuner ferme **la veille à 18 h 00 précises** ; à 18 h 00 pile, le déjeuner du lendemain est déjà fermé. *(R11)*
- **RM-14** — La réservation d'un dîner ferme **le jour même à 10 h 00 précises**. *(R11)*
- **RM-15** — Pour chaque dîner, **100 des 300 places** sont réservées aux résidents de la cité ; avant leur libération, les non-résidents ne peuvent prendre que les **200 autres places**. *(R7)*
- **RM-16** — À partir de **la veille à 18 h 00**, les places réservées aux résidents et encore libres deviennent accessibles à tous. *(R7)*

### 4.3. Menus et responsabilités

- **RM-17** — Le menu d'un service peut être saisi et modifié par le chef **jusqu'à la veille à 18 h 00** ; un menu n'est **jamais supprimé**. *(R6, R9)*
- **RM-18** — Le caissier peut créditer des tickets, lire les cartes et retirer **le jour même** une absence due à une mauvaise lecture de carte. *(R9)*
- **RM-19** — Le gestionnaire peut effectuer une réservation pour un étudiant **après l'heure limite** ou **pendant une suspension**, mais ne peut déroger à aucune autre règle (solde, capacité, places réservées, etc.). *(R9)*
- **RM-20** — Seul le gestionnaire peut consulter les indicateurs d'absence des services passés et de chaque semaine ; le chef ne consulte que les réservations à venir. *(R10)*

### 4.4. Absences, suspension et indicateurs

- **RM-21** — Un repas réservé mais non pris est une **absence** ; une réservation annulée ne compte **pas** comme une absence. *(R8)*
- **RM-22** — À la **troisième absence d'un même mois civil**, l'étudiant ne peut plus réserver pendant **14 jours** : troisième absence le **5 mars**, réservation à nouveau possible **à partir du 19 mars**. *(R8)*
- **RM-23** — Pour un service passé : **repas réservés** = réservations non annulées ; **repas pris** = repas enregistrés comme pris ; **taux d'absence** = `(repas réservés − repas pris) / repas réservés`. *(R10)*
- **RM-24** — Pour une semaine : **taux d'absence hebdomadaire** = `total des absences / total des repas réservés` (et non la moyenne simple des taux par service). *(R10)*
- **RM-25** — Les données initiales sur les étudiants et leurs cartes viennent de la scolarité ; les données de résidence viennent de la cité universitaire. *(R12)*

## 5. Hors périmètre de la première version (avec source)

- **Paiement par le personnel et les invités dans l'application :** ils paient à la caisse, hors application. *(R1)*
- **Modification directe d'une réservation :** annulation suivie d'une nouvelle réservation seulement. *(R3)*
- **Suppression de menus :** interdite. *(R6)*
- **Choix d'un menu végétarien au moment de réserver :** explicitement reporté hors de la première version. *(R13)*

## 6. Questions ouvertes / points à préciser

Les points ci-dessous ne sont pas tranchés dans la demande initiale ni dans les réponses R1 à R13. Ils nécessitent une clarification avec le client.

1. **Taux d'absence sans réservation (R10) :** quelle valeur afficher lorsqu'aucun repas n'a été réservé pour un service ou une semaine (division par zéro) ?
2. **Correction d'une absence (R8, R9) :** si un caissier retire une absence erronée, faut-il recalculer automatiquement le nombre d'absences du mois et lever une éventuelle suspension déclenchée par erreur ?
3. **Import initial (R12) :** quels fichiers/formats et quelle fréquence de mise à jour sont prévus pour les étudiants, les cartes et la résidence ?
4. **Simplicité d'usage (demande initiale) :** quels indicateurs et seuils mesurables permettront de vérifier l'exigence ?
5. **Mode d'identification (R9) :** comment les différents rôles s'authentifient-ils ? Le client définit les permissions, pas le mécanisme technique.

## 7. Vérification de couverture des réponses du client

| Réponse | Sujet couvert dans le document |
|---|---|
| R1 | REQ-F-01 ; RM-01 ; hors périmètre |
| R2 | REQ-F-01, REQ-F-02, REQ-F-06 ; RM-02, RM-03, RM-06 |
| R3 | REQ-F-08 ; RM-07 à RM-09 ; hors périmètre |
| R4 | RM-04, RM-05 |
| R5 | RM-10 à RM-12 |
| R6 | REQ-F-03, REQ-F-07 ; RM-17 ; hors périmètre |
| R7 | RM-15, RM-16 |
| R8 | RM-21, RM-22 |
| R9 | REQ-F-09, REQ-F-10, REQ-F-12 ; RM-18, RM-19 |
| R10 | REQ-F-04, REQ-F-05 ; RM-20, RM-23, RM-24 |
| R11 | RM-13, RM-14 |
| R12 | REQ-F-11 ; RM-25 |
| R13 | Hors périmètre |

