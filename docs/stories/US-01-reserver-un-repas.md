# US-01 — Réserver un repas

**Projet :** Sujet 8 — Restaurant universitaire  
**Source métier :** `responses.md` (réponses du gestionnaire R1 à R13)  
**Équipe :** Amira Midani, Eya Ibn Abdelhedi, Ghofrane Araar

En tant qu’**étudiant titulaire d’une carte du restaurant**, je veux **réserver un déjeuner ou un dîner proposé** afin d’**obtenir un repas à un service précis**.

**Exigences et règles liées :** REQ-F-01 ; RM-01, RM-03 à RM-05, RM-10 à RM-16, RM-22 ; cas de dérogation : REQ-F-10, RM-19.

## Exemples de validation

**Convention des exemples :** une règle citée dans la colonne « Source » correspond à `docs/exigences.md` ; l'absence de conditions particulières suppose une carte valide, un solde suffisant, un service disponible et une capacité non saturée. Chaque ligne est un scénario indépendant.

| N° | Situation / demande | Décision | Source | Code HTTP | Couverture |
|---:|---|---|---|---:|:---:|
| 1 | Lundi 2 mars 2026, 09 h : un étudiant avec 2 tickets réserve le déjeuner du mardi 3 mars (places libres). | acceptée, nouveau solde : 1 ticket | R1–R2 ; RM-01, RM-03 | 201 | ✅ |
| 2 | Même situation, mais solde = 0. | refus : ticket insuffisant | R4 ; RM-04 | 400 | ✅ |
| 3 | Carte inconnue/non titulaire du restaurant : tentative de réservation dans l’application. | refus : étudiant non éligible | R1 ; RM-01 | 400 | ✅ |
| 4 | Une première réservation existe pour le déjeuner du mardi 3 mars ; nouvelle tentative pour le même service. | refus : réservation déjà existante | R4 ; RM-05 | 400 | ✅ |
| 5 | Une réservation du déjeuner du mardi existe ; l’étudiant réserve aussi le dîner de ce mardi, avant sa clôture. | acceptée si toutes les autres règles sont satisfaites | R4 ; RM-05 | 201 | ✅ |
| 6 | Lundi 2 mars à 09 h : demande pour le déjeuner du dimanche 8 mars. | refus : service non proposé le dimanche | R5 ; RM-10 | 400 | ✅ |
| 7 | Lundi 2 mars à 09 h : demande pour le dîner du samedi 7 mars. | refus : dîner non proposé le samedi | R5 ; RM-10 | 400 | ✅ |
| 8 | Lundi 2 mars à 09 h : demande pour le déjeuner du lundi 9 mars, à sept jours. | acceptée si autres règles satisfaites | R5 ; RM-11 | 201 | ✅ |
| 9 | Lundi 2 mars à 09 h : demande pour le déjeuner du mardi 10 mars, à huit jours. | refus : hors fenêtre de sept jours | R5 ; RM-11 | 400 | ✅ |
| 10 | Le déjeuner visé comporte déjà 800 réservations non annulées. | refus : déjeuner complet | R5 ; RM-12 | 400 | ✅ |
| 11 | Le dîner visé comporte déjà 300 réservations non annulées. | refus : dîner complet | R5 ; RM-12 | 400 | ✅ |
| 12 | Lundi 2 mars à 17 h 59 : demande pour le déjeuner du mardi 3 mars. | acceptée si autres règles satisfaites | R11 ; RM-13 | 201 | ✅ |
| 13 | Lundi 2 mars à 18 h 00 précises : demande étudiante pour le déjeuner du mardi 3 mars. | refus : clôture atteinte | R11 ; RM-13 | 400 | ✅ |
| 14 | Mardi 3 mars à 09 h 59 : demande pour le dîner de ce mardi. | acceptée si autres règles satisfaites | R11 ; RM-14 | 201 | ✅ |
| 15 | Mardi 3 mars à 10 h 00 précises : demande étudiante pour le dîner de ce mardi. | refus : clôture atteinte | R11 ; RM-14 | 400 | ✅ |
| 16 | Lundi 2 mars à 17 h : pour le dîner du mardi 3, 200 places non réservées aux résidents sont déjà prises ; un non-résident veut réserver. | refus : quota non-résident épuisé | R7 ; RM-15 | 400 | ✅ |
| 17 | Même situation avant la libération des places, mais un résident réserve alors qu’une place protégée reste libre. | acceptée si autres règles satisfaites | R7 ; RM-15 | 201 | ✅ |
| 18 | Lundi 2 mars à 18 h 00 : pour le dîner du mardi 3, 200 places générales sont prises et des places protégées restent libres ; un non-résident réserve. | acceptée : places protégées libérées, sous réserve du plafond total | R7 ; RM-16 | 201 | ✅ |
| 19 | Jeudi 5 mars : la troisième absence du même mois civil est constatée ; l’étudiant tente de réserver le dîner du vendredi 6 mars. | refus : suspension de 14 jours | R8 ; RM-22 | 400 | ✅ |
| 20 | Jeudi 19 mars à 09 h : l’étudiant suspendu depuis le 5 mars réserve le dîner de ce jeudi. | acceptée si autres règles satisfaites | R8 ; RM-22 | 201 | ✅ |
| 21 | Le gestionnaire réserve pour un étudiant le lundi 2 mars à 19 h le déjeuner du mardi 3 ; places et tickets suffisants. | acceptée, dérogation à la clôture | R9 ; RM-19 | 201 | ✅ |
| 22 | Le gestionnaire tente de réserver pour un étudiant qui n’a aucun ticket. | refus : le gestionnaire ne déroge pas au solde | R9 ; RM-04, RM-19 | 400 | ✅ |
| 23 | Le gestionnaire tente de réserver un déjeuner déjà saturé à 800 places. | refus : le gestionnaire ne déroge pas à la capacité | R9 ; RM-12, RM-19 | 400 | ✅ |

**Couverture :** ✅ = l’exemple a ses deux tests dans `tests/test_us01_exemples.py` (`test_regle[exemple N]` et `test_contrat[exemple N]`).

## Critères d’acceptation

- [x] **Étant donné** une carte valide avec deux tickets et un service ouvert disposant de places, **quand** l’étudiant réserve, **alors** le système confirme immédiatement, crée la réservation et débite exactement un ticket (R2, RM-03).
- [x] **Étant donné** une carte avec un solde nul, **quand** l’étudiant tente de réserver, **alors** le système refuse sans créer de réservation ni rendre le solde négatif (R4, RM-04).
- [x] **Étant donné** une réservation déjà existante pour un service, **quand** le même étudiant tente d’en obtenir une deuxième pour ce service, **alors** la demande est refusée (R4, RM-05).
- [x] **Étant donné** une date hors jours de service ou au-delà des sept jours autorisés, **quand** l’étudiant réserve, **alors** la demande est refusée sans débit (R5, RM-10, RM-11).
- [x] **Étant donné** un déjeuner avec 800 réservations ou un dîner avec 300 réservations, **quand** une nouvelle réservation est demandée, **alors** elle est refusée pour capacité atteinte (R5, RM-12).
- [x] **Étant donné** le lundi à 18 h 00 précises pour le déjeuner du lendemain, **quand** un étudiant réserve, **alors** la demande est refusée car le délai est expiré (R11, RM-13).
- [x] **Étant donné** le mardi à 10 h 00 précises pour le dîner du même jour, **quand** un étudiant réserve, **alors** la demande est refusée (R11, RM-14).
- [x] **Étant donné** un dîner avant libération des places résidents et 200 places générales occupées, **quand** un non-résident réserve, **alors** la demande est refusée ; un résident peut réserver si une place lui reste accessible (R7, RM-15).
- [x] **Étant donné** la veille à 18 h 00 et des places protégées encore libres, **quand** un non-résident réserve, **alors** il peut utiliser l’une de ces places sous réserve du plafond de 300 (R7, RM-16).
- [x] **Étant donné** une troisième absence au cours du mois civil le 5 mars, **quand** l’étudiant réserve avant le 19 mars, **alors** la demande est refusée ; à partir du 19 mars elle est recevable si les autres règles sont remplies (R8, RM-22).
- [x] **Étant donné** qu’un gestionnaire réserve pour un étudiant après la clôture, **quand** la carte dispose d’un ticket et que capacité et quotas sont respectés, **alors** la réservation est confirmée ; sans ticket elle est refusée (R9, RM-19).

## Précisions

- La réservation principale est une opération de création ; son contrat au TP3 sera `POST /reservations`.
- La réponse HTTP 201/400 est une convention retenue pour le TP3 ; le client ne spécifie pas lui-même le protocole HTTP.
- Les dates des exemples sont des situations de test (semaine du 2 au 9 mars 2026), non des dates de fonctionnement imposées par le client.

## Questions ouvertes

- R10 : quand un service est vide, la valeur du taux d’absence reste à préciser, mais cela n’empêche pas de commencer la réservation.

