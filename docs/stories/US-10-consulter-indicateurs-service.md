# US-10 — Consulter les indicateurs d’un service passé

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **gestionnaire**, je veux **voir le nombre de réservations, de repas pris et le taux d’absence d’un service passé** afin de **évaluer les absences et le gaspillage lié aux réservations**.

**Exigences et règles liées :** REQ-F-05 ; RM-20, RM-21, RM-23.

## Critères d’acceptation

- [ ] **Étant donné** un service passé avec 100 réservations non annulées et 90 repas pris, **quand** le gestionnaire le consulte, **alors** le système affiche 100, 90 et un taux d’absence de 10 % (R10).
- [ ] **Étant donné** 10 réservations annulées avant clôture et 100 réservations restantes, **quand** les indicateurs sont calculés, **alors** les 10 annulations sont exclues du nombre de réservations retenu (R10).
- [ ] **Étant donné** un chef de cuisine, **quand** il tente de consulter le taux d’absence d’un service passé, **alors** l’accès est interdit (R10, RM-20).

## Questions ouvertes

- R10 : quelle valeur renvoyer si le service ne compte aucune réservation, afin d’éviter une division par zéro ? Cette règle doit être clarifiée pour couvrir tous les cas.

