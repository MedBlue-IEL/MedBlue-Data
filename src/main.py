from contextlib import asynccontextmanager
from typing import AsyncGenerator
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import DBAPIError, IntegrityError
from routers import (projects, campaign_events, habitats, municipalities,
                     stations, station_geometries, sampling_events, carlit,
                     species, occurrences, measurements,
                     measurement_geometries, assets)


# 💡 The modern way to handle setup and cleanup logic in FastAPI
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    from database import seed_db
    # Startup: Load static data tables in your PostgreSQL database
    seed_db()
    yield
    # Shutdown: Clean up operations go here if needed (e.g. closing connection pools)


app = FastAPI(lifespan=lifespan)


# 1. Catch standard DB constraints (Foreign Keys, Unique constraints, Not-Null)
@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    # Extract clean PostgreSQL primary message if available (psycopg3)
    pg_message = getattr(getattr(exc.orig, "diag", None), "message_primary", None)
    detail = pg_message or str(exc.orig)

    return JSONResponse(
        status_code=400,
        content={"detail": detail},
    )


# 2. Catch custom PL/pgSQL trigger RAISE EXCEPTION errors (e.g., invalid habitat_codes)
@app.exception_handler(DBAPIError)
async def dbapi_error_handler(request: Request, exc: DBAPIError):
    # SQLSTATE 'P0001' is the default error code for PL/pgSQL RAISE EXCEPTION
    sqlstate = getattr(exc.orig, "sqlstate", None)
    pg_message = getattr(getattr(exc.orig, "diag", None), "message_primary", None)

    if sqlstate == "P0001" and pg_message:
        return JSONResponse(
            status_code=422,
            content={"detail": pg_message},
        )

    # Log the full traceback to your pytest / server console!
    print("\nUnhandled database error on %s", request.url.path)
    print("\nDB ERROR:", repr(exc.orig))
    return JSONResponse(
        status_code=500,
        content={
            "detail": f"Internal database error: {pg_message or str(exc.orig)}"
        },
    )


# Register the modular router
app.include_router(projects.router)
app.include_router(campaign_events.router)
app.include_router(habitats.router)
app.include_router(municipalities.router)
app.include_router(stations.router)
app.include_router(station_geometries.router)
app.include_router(sampling_events.router)
app.include_router(carlit.router)
app.include_router(species.router)
app.include_router(occurrences.router)
app.include_router(measurements.router)
app.include_router(measurement_geometries.router)
app.include_router(assets.router)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"status": "ok", "message": "MedBlue-Data Successfully Deployed"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)
