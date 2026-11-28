# US-08 — Modifier un menu

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **chef de cuisine**, je veux **mettre à jour le menu d’un service avant la limite autorisée** afin de **corriger les informations de cuisine sans effacer l’historique métier**.

**Exigences et règles liées :** REQ-F-03 ; RM-17.

## Critères d’acceptation

- [ ] **Étant donné** un menu déjà saisi pour un service futur, **quand** le chef le modifie avant la veille à 18 h 00, **alors** la nouvelle version est enregistrée (R6, RM-17).
- [ ] **Étant donné** la veille à 18 h 00 précises ou plus tard, **quand** le chef tente une modification, **alors** elle est refusée (R6, RM-17).
- [ ] **Étant donné** un menu existant, **quand** une suppression est demandée, **alors** elle est refusée : le client interdit de supprimer les menus (R6, RM-17).

