import datetime
from typing import Literal

from fastapi import FastAPI, Header
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse

from app.depot import Depot
from app.modeles import DemandeReservation, Erreur, Etudiant, ReservationCreee
from app.service import RegleNonRespectee, ServiceReservation


def creer_app(depot, horloge=datetime.datetime.now):
    service = ServiceReservation(depot, horloge)
    app = FastAPI(title="API du restaurant universitaire - Réservation des repas", version="1.0.0")

    @app.exception_handler(RequestValidationError)
    def demande_mal_ecrite(requete, erreur):
        return JSONResponse(status_code=400, content={
            "code": "DEMANDE_MAL_ECRITE",
            "message": "Demande mal écrite : idEtudiant et idService sont obligatoires."})

    @app.post("/reservations", summary="Réserver un repas (US-01)", status_code=201,
              response_model=ReservationCreee,
              response_description="Réservation confirmée et un ticket débité (R2)",
              responses={400: {"model": Erreur, "description":
                               "Demande refusée parce qu'une règle métier n'est pas respectée"}})
    def creer_reservation(demande: DemandeReservation,
                          x_role: Literal["etudiant", "gestionnaire"] = Header(
                              default="etudiant",
                              description="Rôle de la personne qui réserve, en attendant "
                                          "l'authentification (gestionnaire : RM-19).")):
        try:
            return service.demander_reservation(demande, x_role)
        except RegleNonRespectee as refus:
            return JSONResponse(status_code=400,
                                content={"code": refus.code, "message": refus.message})

    app.openapi = lambda: contrat(app)
    return app


def contrat(app):
    """Le contrat affiché sur /docs. FastAPI y ajoute une réponse 422 que notre
    contrat n'a pas (une demande mal écrite reçoit 400) : on la retire."""
    if app.openapi_schema is None:
        schema = get_openapi(title=app.title, version=app.version, routes=app.routes)
        for operations in schema["paths"].values():
            for operation in operations.values():
                operation["responses"].pop("422", None)
        for nom in ("HTTPValidationError", "ValidationError"):
            schema["components"]["schemas"].pop(nom, None)
        app.openapi_schema = schema
    return app.openapi_schema


def depot_de_demonstration():
    """Quelques étudiants pour essayer l'API sur /docs. Ils reviennent à chaque redémarrage."""
    depot = Depot()
    depot.ajouter_etudiants([
        Etudiant(id_etudiant="ETU-042", numero_carte="CARTE-042", solde_tickets=2),
        Etudiant(id_etudiant="ETU-007", numero_carte="CARTE-007", solde_tickets=5, resident_cite=True),
        Etudiant(id_etudiant="ETU-000", numero_carte="CARTE-000", solde_tickets=0),
    ])
    return depot


# L'application lancée par : uvicorn app.main:app --reload
app = creer_app(depot_de_demonstration())