# TP1 — Cadrage du projet

**Sujet 8 : Restaurant universitaire — Réservation des repas**  
**Module :** Génie Logiciel  
**Équipe :** Eya Ibn Abdelhedi, Amira Midani, Ghofrane Araar  
**Année universitaire :** 2026–2027

## 1. Vision du projet

### 1.1. Problème métier (Q1)

Le restaurant universitaire rencontre des difficultés pour prévoir le nombre de repas nécessaires chaque jour. Cette situation entraîne du gaspillage alimentaire lorsque les repas préparés ne sont pas consommés, ainsi que des pénuries certains soirs.

**Solution déjà évoquée par le client :** « Nous voulons une application de réservation des repas. »

### 1.2. Parties prenantes (Q2)

| Partie prenante | Rôle et attentes |
|---|---|
| Étudiants | Réserver leurs repas à l'avance avec leurs tickets. |
| Caissiers | Gérer les tickets et contrôler l'entrée au restaurant. |
| Chef de cuisine | Gérer les menus et connaître le nombre de repas à préparer. |
| Gestionnaire | Suivre le gaspillage alimentaire. |
| Étudiants résidant à la cité universitaire | Pouvoir trouver un repas chaque soir. |
| Représentants des étudiants | Permettre la réservation des repas le matin même. |

### 1.3. Objectifs SMART (Q3)

**OBJ-01 — Réduction du gaspillage alimentaire**  
Réduire le nombre de repas gaspillés de [valeur actuelle à mesurer] à [valeur cible à valider] dans un délai de [à valider] après la mise en service du système.

**OBJ-02 — Réduction des pénuries de repas**  
Réduire le nombre de soirées marquées par une insuffisance de repas de [valeur actuelle à mesurer] à [valeur cible à valider] sur une période de [à valider].

### 1.4. Objectif difficile à mesurer (Q4)

La simplicité d'utilisation de l'application est difficile à mesurer, car cette notion est subjective. Pour la rendre vérifiable, il faut définir des indicateurs, comme le temps moyen nécessaire pour réserver un repas ou le taux de réussite des étudiants lors d'un test utilisateur. Les valeurs cibles doivent être validées avec le client.

## 2. Périmètre du projet

### 2.1. Classification des éléments du projet (Q5)

| Élément | Catégorie | Source / justification |
|---|---|---|
| 1. Réserver des repas à l'avance avec des tickets | Dans le périmètre | « Les étudiants doivent pouvoir réserver leurs repas à l'avance avec leurs tickets. » |
| 2. Gérer les tickets | Dans le périmètre | « Les caissiers gèrent les tickets et contrôlent l'entrée. » |
| 3. Contrôler l'entrée au restaurant | Dans le périmètre | Même phrase, explicitement demandée. |
| 4. Gérer les menus | Dans le périmètre | « Le chef de cuisine doit gérer les menus [...] » |
| 5. Connaître le nombre de repas à préparer | Dans le périmètre | « [...] et connaître le nombre de repas à préparer. » |
| 6. Suivre le gaspillage alimentaire | Dans le périmètre | « Le gestionnaire veut suivre le gaspillage. » |
| 7. Accès depuis un téléphone | Contrainte | « L'application doit être disponible sur téléphone [...] » |
| 8. Simplicité d'utilisation | Contrainte / BNF à préciser | « [...] et très simple à utiliser. » |
| 9. Les tickets sont numériques | Hypothèse | Non précisé — à valider. |
| 10. Chaque étudiant possède un compte universitaire pour se connecter | Hypothèse | Non précisé — à valider. |
| 11. Nature des tickets : physiques ou numériques ? | Point ouvert | Le type de ticket n'est pas précisé. |
| 12. Une authentification est-elle nécessaire ? | Point ouvert | Le mode d'identification n'est pas indiqué. |
| 13. Quelle est la date limite de réservation ? | Point ouvert | Le chef demande une prévision à J−2, les représentants souhaitent réserver le matin même. |
| 14. Comment garantir le dîner aux étudiants de la cité ? | Point ouvert | La garantie est demandée, mais son fonctionnement n'est pas défini. |
| 15. Quelles mesures appliquer aux étudiants qui réservent sans venir ? | Point ouvert | Le client signale le problème sans préciser les mesures à prendre. |

### 2.2. Éléments hors périmètre (Q6)

Le paiement des repas par carte bancaire en ligne n'est pas mentionné dans la demande initiale du client. Il n'est donc pas justifié de l'intégrer automatiquement au périmètre du projet, puisque le client évoque uniquement la réservation des repas avec des tickets.

Cependant, les informations fournies ne permettent pas d'affirmer que cette fonctionnalité est définitivement exclue. Elle peut donc être considérée comme un point ouvert, à clarifier avec le client avant toute décision.

## 3. Premières exigences

### 3.1. Identification des exigences fonctionnelles et non fonctionnelles (Q7)

| ID | Exigence | Type | Source de la demande |
|---|---|---|---|
| REQ-F-01 | Le système doit permettre aux étudiants de réserver leurs repas à l'avance avec leurs tickets. | F | « Les étudiants doivent pouvoir réserver leurs repas à l'avance avec leurs tickets. » |
| REQ-F-02 | Le système doit permettre aux caissiers de contrôler l'entrée au restaurant. | F | « Les caissiers gèrent les tickets et contrôlent l'entrée. » |
| REQ-F-03 | Le système doit permettre au chef de cuisine de gérer les menus. | F | « Le chef de cuisine doit gérer les menus [...] » |
| REQ-F-04 | Le système doit permettre au chef de cuisine de consulter le nombre de repas à préparer. | F | « [...] et connaître le nombre de repas à préparer. » |
| REQ-F-05 | Le système doit permettre au gestionnaire de suivre le gaspillage alimentaire. | F | « Le gestionnaire veut suivre le gaspillage. » |
| REQ-NF-01 | Le système doit être accessible depuis un téléphone. | NF | « L'application doit être disponible sur téléphone [...] » |

### 3.2. Analyse critique des exigences (Q8)

**Exigence 1 :** « Le système doit permettre aux caissiers de gérer les tickets. »

Cette exigence est ambiguë, car le terme « gérer » ne précise pas les opérations attendues. Il peut s'agir de créer, attribuer, vérifier ou annuler des tickets.

**Question à poser au client :** Quelles opérations doivent être incluses dans la gestion des tickets ?

**Exigence 2 :** « L'application doit être disponible sur Android et iOS. »

Cette formulation impose des plateformes spécifiques alors que le client demande simplement une application disponible sur téléphone. Le choix de développer des applications natives Android et iOS n'est pas justifié.

**Formulation corrigée :** « Le système doit être accessible depuis un téléphone. »

### 3.3. Analyse de l'exigence « très simple à utiliser » (Q9)

L'expression « très simple à utiliser » est subjective et ne constitue pas une exigence directement vérifiable. Elle ne précise aucun critère permettant d'évaluer la facilité d'utilisation de l'application.

Pour rendre cette exigence mesurable, plusieurs questions doivent être posées au client :

- Quel est le temps maximal acceptable pour effectuer une réservation ?
- Combien d'étapes au maximum un étudiant devrait-il effectuer pour réserver un repas ?
- Quel taux de réussite est attendu lors d'un test utilisateur ?
- L'application doit-elle pouvoir être utilisée sans formation préalable ?

Les indicateurs et les valeurs cibles devront être validés avec le client avant de formaliser une exigence définitive.

## 4. Analyse critique assistée par IA

### 4.1. Évaluation des propositions de l'IA (Q10)

| Proposition de l'IA | Décision | Justification |
|---|---|---|
| 1. Clarifier la contradiction entre la préparation à J−2 et les réservations le matin même. | Acceptée | Les deux attentes sont explicitement mentionnées et doivent être conciliées. |
| 2. Préciser comment garantir le dîner aux étudiants de la cité universitaire. | Acceptée | La demande impose cette garantie sans définir son fonctionnement. |
| 3. Prévoir une suspension automatique après trois réservations non honorées. | À valider | Le problème des absences est mentionné, mais aucune sanction ni seuil n'est fixé. |
| 4. Permettre aux étudiants d'annuler une réservation. | À valider | Fonction plausible, mais non demandée explicitement. |
| 5. Limiter le nombre de repas réservables par étudiant. | À valider | Aucune limite de réservation n'est précisée. |
| 6. Envoyer automatiquement un SMS de rappel 24 heures avant le repas. | Rejetée comme exigence | Les notifications et leur délai ne figurent pas dans la demande. |
| 7. Développer obligatoirement une application native Android et iOS. | Rejetée | Le client exige un accès par téléphone, sans imposer de technologie. |
| 8. Clarifier la manière de mesurer le gaspillage alimentaire. | Acceptée | Le gestionnaire souhaite suivre le gaspillage, mais les indicateurs ne sont pas définis. |

### 4.2. Identification d'une proposition inventée (Q11)

**Proposition identifiée :** « Le système doit envoyer automatiquement un SMS de rappel aux étudiants 24 heures avant chaque repas réservé. »

Cette proposition paraît pertinente, car elle pourrait réduire les absences et limiter le gaspillage alimentaire.

Cependant, elle n'est pas mentionnée dans la demande du client. Son adoption introduirait une fonctionnalité supplémentaire, des coûts et des contraintes techniques non validés.

**Conclusion :** Une proposition de l'IA, même pertinente, ne doit pas être transformée en exigence sans confirmation du client.

### 4.3. Apport de l'IA dans l'analyse (Q12)

L'analyse assistée par IA a permis de soulever une question supplémentaire concernant la mesure du gaspillage alimentaire.

En effet, le client souhaite suivre le gaspillage, mais ne précise pas comment le calculer : faut-il compter les repas préparés mais non servis, les repas réservés mais non récupérés ou également les restes alimentaires ?

Cette ambiguïté montre qu'il est nécessaire de définir précisément les indicateurs de gaspillage avec le client avant de finaliser les exigences.
