# US-12 — Réserver avec dérogation autorisée

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **gestionnaire**, je veux **réserver un repas pour un étudiant après la clôture ou pendant sa suspension** afin de **traiter les situations exceptionnelles prévues par le client**.

**Exigences et règles liées :** REQ-F-10 ; RM-03 à RM-05, RM-10 à RM-16, RM-19, RM-22.

## Critères d’acceptation

- [ ] **Étant donné** un déjeuner déjà fermé mais ayant des places disponibles et une carte avec un ticket, **quand** le gestionnaire réserve pour l’étudiant, **alors** la demande est acceptée et un ticket est débité (R9).
- [ ] **Étant donné** un étudiant suspendu mais éligible à toutes les autres règles, **quand** le gestionnaire réserve pour lui, **alors** l’exception de suspension est autorisée (R9).
- [ ] **Étant donné** une carte à solde nul, **quand** le gestionnaire tente une réservation, **alors** l’opération est refusée (R9, RM-04).
- [ ] **Étant donné** un dîner complet à 300 réservations, **quand** le gestionnaire demande une réservation, **alors** l’opération est refusée (R9, RM-12).
- [ ] **Étant donné** un non-résident alors que les 200 places non réservées aux résidents sont épuisées avant la libération, **quand** le gestionnaire réserve pour lui, **alors** l’opération est refusée (R9, RM-15, RM-19).

