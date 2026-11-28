# US-05 — Enregistrer un repas comme pris

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant que **caissier**, je veux **passer la carte à l’entrée pour enregistrer un repas réservé comme pris** afin de **contrôler le service effectif des repas**.

**Exigences et règles liées :** REQ-F-02 ; RM-06, RM-21, RM-23.

## Critères d’acceptation

- [ ] **Étant donné** un repas réservé pour le service en cours, **quand** la carte est lue à l’entrée, **alors** le repas devient « pris » (R2, RM-06).
- [ ] **Étant donné** un service sans réservation pour cette carte, **quand** la carte est lue, **alors** aucun repas n’est marqué comme pris pour ce service (R2).
- [ ] **Étant donné** un repas déjà marqué « pris », **quand** la carte est lue à nouveau, **alors** le système ne comptabilise pas un second repas pris pour cette réservation (cohérence des indicateurs de R10).
- [ ] **Étant donné** un repas pris enregistré, **quand** le gestionnaire consulte ensuite les indicateurs du service passé, **alors** le nombre de repas pris comprend ce passage (R10, RM-23).

