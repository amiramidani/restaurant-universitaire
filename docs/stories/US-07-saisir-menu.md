# US-07 — Saisir le menu d’un service

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **chef de cuisine**, je veux **enregistrer le menu d’un service** afin de **informer le restaurant du menu prévu**.

**Exigences et règles liées :** REQ-F-03 ; RM-17.

## Critères d’acceptation

- [ ] **Étant donné** un service dont la veille à 18 h 00 n’est pas atteinte, **quand** le chef saisit son menu, **alors** le menu est enregistré (R6, RM-17).
- [ ] **Étant donné** la veille du service à 18 h 00 précises, **quand** le chef tente une saisie, **alors** l’opération est refusée selon la limite temporelle (R6, RM-17).
- [ ] **Étant donné** un caissier, **quand** il tente de saisir un menu, **alors** il n’est pas autorisé à le faire (R9).

