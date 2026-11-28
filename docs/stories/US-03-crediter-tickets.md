# US-03 — Créditer une carte en tickets

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **caissier**, je veux **ajouter au solde de la carte les tickets achetés à la caisse** afin de **rendre ces tickets disponibles pour de futures réservations**.

**Exigences et règles liées :** REQ-F-06 ; RM-02, RM-03.

## Critères d’acceptation

- [ ] **Étant donné** une carte ayant 2 tickets, **quand** un caissier en crédite 3 achetés à la caisse, **alors** le nouveau solde est 5 et l’opération apparaît dans l’historique (R2, R6).
- [ ] **Étant donné** une carte ayant 0 ticket, **quand** le caissier crédite 1 ticket acheté, **alors** le solde devient 1 (R2).
- [ ] **Étant donné** un étudiant qui tente d’effectuer lui-même une opération de crédit, **quand** il utilise le système, **alors** cette action lui est interdite (R9).

## Questions ouvertes

- R6 : le détail de l’historique (date, caissier, référence de vente) n’est pas défini ; ces données additionnelles sont à valider.

