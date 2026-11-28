# US-06 — Retirer une absence erronée

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **caissier**, je veux **retirer le jour même une absence causée par une mauvaise lecture de carte** afin de **éviter de sanctionner injustement un étudiant**.

**Exigences et règles liées :** REQ-F-09 ; RM-18, RM-21, RM-22.

## Critères d’acceptation

- [ ] **Étant donné** une absence erronée liée à une mauvaise lecture de carte, **quand** le caissier la retire le jour même, **alors** cette absence ne demeure pas comptabilisée comme telle (R9).
- [ ] **Étant donné** une tentative de correction un autre jour, **quand** le caissier intervient, **alors** elle est refusée (R9, RM-18).
- [ ] **Étant donné** un étudiant qui tente cette opération, **quand** il accède au système, **alors** cette action n’est pas autorisée pour son rôle (R9).

## Questions ouvertes

- R8–R9 : lorsqu’une troisième absence erronée a déclenché une suspension, la suppression de cette absence annule-t-elle automatiquement la suspension ? Ce point peut bloquer l’implémentation complète de la correction.

