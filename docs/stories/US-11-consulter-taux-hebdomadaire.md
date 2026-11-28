# US-11 — Consulter le taux d’absence hebdomadaire

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **gestionnaire**, je veux **consulter le total des absences et le taux d’absence d’une semaine** afin de **mesurer l’évolution des absences dans le restaurant**.

**Exigences et règles liées :** REQ-F-05 ; RM-20, RM-24.

## Critères d’acceptation

- [ ] **Étant donné** deux services passés totalisant 30 réservations et 6 absences, **quand** le gestionnaire consulte la semaine, **alors** le taux affiché est 6 / 30 = 20 % (R10).
- [ ] **Étant donné** des services ayant chacun un taux distinct et des volumes différents, **quand** le taux hebdomadaire est calculé, **alors** il résulte des sommes d’absences et de réservations, pas d’une moyenne simple des taux (R10, RM-24).
- [ ] **Étant donné** un caissier, **quand** il demande cet indicateur, **alors** le système refuse l’accès (R10, RM-20).

## Questions ouvertes

- R10 : définir le résultat lorsque le total de réservations de la semaine est égal à zéro.
- R10 : quelle définition de la semaine utiliser (par exemple lundi–dimanche) ? Le client n’a pas précisé ce calendrier.

