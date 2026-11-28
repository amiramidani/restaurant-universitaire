# US-04 — Consulter le solde et l’historique d’une carte

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **caissier**, je veux **consulter le solde et l’historique d’une carte** afin de **contrôler la situation des tickets d’un étudiant**.

**Exigences et règles liées :** REQ-F-07 ; RM-02, RM-03, RM-07.

## Critères d’acceptation

- [ ] **Étant donné** une carte connue, **quand** le caissier l’ouvre, **alors** le solde actuel est affiché (R6).
- [ ] **Étant donné** une carte avec un achat et un débit de réservation, **quand** le caissier consulte l’historique, **alors** les deux opérations figurent dans l’historique (R2, R6).
- [ ] **Étant donné** une annulation réalisée avant clôture, **quand** le caissier consulte le solde, **alors** le ticket restitué est pris en compte (R3).

## Questions ouvertes

- R6 : quelles colonnes exactes l’historique doit-il présenter et jusqu’à quelle ancienneté ?

