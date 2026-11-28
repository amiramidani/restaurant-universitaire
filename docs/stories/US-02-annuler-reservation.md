# US-02 — Annuler une réservation

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **étudiant**, je veux **annuler une réservation qui m’appartient avant la clôture du service** afin de **récupérer le ticket si je ne souhaite plus venir**.

**Exigences et règles liées :** REQ-F-08 ; RM-07 à RM-09.

## Critères d’acceptation

- [ ] **Étant donné** ma réservation du déjeuner du mardi et lundi 17 h 59, **quand** je l’annule, **alors** son ticket est immédiatement recrédité et la réservation n’est plus active (R3, RM-07).
- [ ] **Étant donné** le même déjeuner et lundi 18 h 00, **quand** je tente d’annuler, **alors** le système refuse et ne rend pas le ticket (R3, R11, RM-08, RM-13).
- [ ] **Étant donné** la réservation d’un autre étudiant, **quand** je tente de l’annuler, **alors** je ne peux pas le faire (R9).
- [ ] **Étant donné** une demande de modification directe, **quand** elle est présentée, **alors** elle n’est pas proposée : il faut annuler puis réserver de nouveau (R3, RM-09).

