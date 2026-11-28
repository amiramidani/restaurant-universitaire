# US-09 — Consulter les réservations à venir

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **chef de cuisine**, je veux **connaître le nombre de repas réservés pour chaque service futur** afin de **organiser la préparation des repas**.

**Exigences et règles liées :** REQ-F-04 ; RM-20.

## Critères d’acceptation

- [ ] **Étant donné** un déjeuner futur ayant 125 réservations actives, **quand** le chef consulte le service, **alors** il voit 125 réservations à venir (R10).
- [ ] **Étant donné** une réservation annulée pour ce service, **quand** le chef consulte le nombre à venir, **alors** l’annulation n’est plus comptée dans les réservations actives (R3, R10).
- [ ] **Étant donné** un chef de cuisine, **quand** il consulte le service futur, **alors** il ne voit pas les indicateurs d’absences réservés au gestionnaire (R10, RM-20).

