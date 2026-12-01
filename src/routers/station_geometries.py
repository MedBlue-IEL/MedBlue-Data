from typing import cast, List, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy import case, func, select as sa_select
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select
from sqlmodel.sql.expression import SelectOfScalar, col  # Import the type wrapper

import uuid
from database import get_session
from models.station_geometries import StationGeometry, StationGeometryCreate, StationGeometryUpdate, \
    StationGeometryReadWithGeoJSON, StationGeometryRead

router = APIRouter(prefix="/station_geometries", tags=["StationGeometries"])


# CREATE a new station_geometry
@router.post("/", response_model=StationGeometry, status_code=status.HTTP_201_CREATED)
def create_station_geometry(station_geometry: StationGeometryCreate,
                            session: Session = Depends(get_session)) -> StationGeometry:
    # Convert the clean schema payload into the real DB Table format
    db_station_geometry = StationGeometry.model_validate(station_geometry)
    try:
        session.add(db_station_geometry)
        session.commit()
        session.refresh(db_station_geometry)

        # Returns the created hero, which now safely includes the database-generated ID
        return db_station_geometry
    except IntegrityError as e:
        session.rollback()
        print(f"Error creating station_geometry: {e}")
        raise HTTPException(status_code=500, detail=f"Foreign Key error: {e.orig}")


# READ all station_geometries (with simple pagination limits)
@router.get("/", response_model=list[StationGeometryRead])
def read_station_geometries(offset: int = 0, limit: int = 100, session: Session = Depends(get_session)):
    statement = sa_select(
        StationGeometry.id,
        StationGeometry.uuid,
        StationGeometry.station_id,
        StationGeometry.remarks,
        StationGeometry.created,
        StationGeometry.modified
    ).offset(offset).limit(limit)
    station_geometries = session.exec(statement).all()
    return station_geometries


# 2. Map Endpoint (For Leaflet - supports optional bbox and optional meter tolerance)
@router.get("/map", response_model=List[StationGeometryReadWithGeoJSON])
def get_station_geometries_for_map(
        bbox: Optional[str] = Query(
            default=None,
            description="Leaflet bounds as 'min_lon,min_lat,max_lon,max_lat' (EPSG:4326). Omit for all.",
            examples=["-8.45,43.30,-8.30,43.40"],
        ),
        tolerance: Optional[float] = Query(
            default=None,
            ge=0,
            description="Simplification tolerance in meters (EPSG:25830). Omit for full detail.",
        ),
        station_id: Optional[int] = Query(
            default=None, description="Optional filter by station ID"
        ),
        session: Session = Depends(get_session),
) -> List[StationGeometryReadWithGeoJSON]:
    # 1. Apply optional simplification in EPSG:25830 (meters) before transforming to 4326
    geom_expr = case(
        (
            func.ST_NPoints(StationGeometry.geometry) > 10,
            func.ST_SimplifyPreserveTopology(StationGeometry.geometry, tolerance),
        ),
        else_=StationGeometry.geometry,
    )

    geojson_expr = func.ST_AsGeoJSON(func.ST_Transform(geom_expr, 4326)).label(
        "geojson"
    )

    statement = sa_select(
        StationGeometry.id,
        StationGeometry.uuid,
        StationGeometry.station_id,
        StationGeometry.remarks,
        StationGeometry.created,
        StationGeometry.modified,
        geojson_expr,
    )

    # 2. Apply optional bounding box filter
    if bbox is not None:
        try:
            min_lon, min_lat, max_lon, max_lat = map(float, bbox.split(","))
        except ValueError:
            raise HTTPException(
                status_code=400,
                detail="Invalid bbox format. Expected 'min_lon,min_lat,max_lon,max_lat'.",
            )

        # Create 4326 envelope and transform to 25830 so PostGIS uses the spatial index
        bbox_25830 = func.ST_Transform(
            func.ST_MakeEnvelope(min_lon, min_lat, max_lon, max_lat, 4326), 25830
        )
        statement = statement.where(
            func.ST_Intersects(StationGeometry.geometry, bbox_25830)
        )

    if station_id is not None:
        statement = statement.where(col(StationGeometry.station_id) == station_id)

    rows = session.exec(statement).all()
    return [StationGeometryReadWithGeoJSON.model_validate(row) for row in rows]


# READ a single station_geometry by ID
@router.get("/{station_geometry_id}", response_model=StationGeometryReadWithGeoJSON)
def read_station_geometry(station_geometry_id: int,
                          session: Session = Depends(get_session)) -> StationGeometryReadWithGeoJSON:
    # Select metadata columns + transform geom from 25830 to 4326 and output as GeoJSON string
    statement = sa_select(
        StationGeometry.id,
        StationGeometry.uuid,
        StationGeometry.station_id,
        StationGeometry.remarks,
        StationGeometry.created,
        StationGeometry.modified,
        func.ST_AsGeoJSON(func.ST_Transform(StationGeometry.geometry, 4326)).label(
            "geojson"
        ),
    ).where(col(StationGeometry.id) == station_geometry_id)

    result = session.exec(statement).first()
    if not result:
        raise HTTPException(status_code=404, detail="Station geometry not found")

    return StationGeometryReadWithGeoJSON.model_validate(result)


# READ a single station_geometry by uuid
@router.get("/code/{station_geometry_uuid}", response_model=StationGeometry)
def read_station_geometry_by_uuid(station_geometry_uuid: uuid.UUID,
                                  session: Session = Depends(get_session)) -> StationGeometry:
    # 1. Build the select statement filtering by the unique field
    statement: SelectOfScalar[StationGeometry] = cast(
        SelectOfScalar[StationGeometry],
        select(StationGeometry).where(col(StationGeometry.uuid) == station_geometry_uuid)
    )

    # 2. Execute the statement and get the first result or None
    station_geometry = session.exec(statement).first()
    if not station_geometry:
        raise HTTPException(status_code=404, detail="StationGeometry not found")
    return station_geometry


# GET multiple station_geometry by station_id
@router.get("/station/{station_id}", response_model=list[StationGeometryRead])
def read_station_geometries_by_station_id(station_id: int, offset: int = 0, limit: int = 100,
                                          session: Session = Depends(get_session)) -> list[
    StationGeometryRead]:
    # 1. Build the select statement filtering by the foreign key
    statement = sa_select(
        StationGeometry.id,
        StationGeometry.uuid,
        StationGeometry.station_id,
        StationGeometry.remarks,
        StationGeometry.created,
        StationGeometry.modified
    ).where(col(StationGeometry.station_id) == station_id).offset(offset).limit(limit)

    # 2. Execute the statement and get the first result or None
    campaign_events = session.exec(statement)
    if not campaign_events:
        raise HTTPException(status_code=404, detail="StationGeometry for Station Id not found")
    return list(campaign_events)


# PATCH/UPDATE an existing station_geometry
# Swagger UI will display a dynamic payload with NO ID field included.
@router.patch("/{station_geometry_id}", response_model=StationGeometry)
def update_station_geometry(station_geometry_id: int, updated_data: StationGeometryUpdate,
                            session: Session = Depends(get_session)):
    # Look up the existing record in Postgres
    db_station_geometry = session.get(StationGeometry, station_geometry_id)
    if not db_station_geometry:
        raise HTTPException(status_code=404, detail="StationGeometry not found")

    # Extract only the data sent by the client, ignoring empty/unset values
    update_data = updated_data.model_dump(exclude_unset=True)

    # Merge the updated attributes onto our existing database record object
    for key, value in update_data.items():
        setattr(db_station_geometry, key, value)

    session.add(db_station_geometry)
    session.commit()
    session.refresh(db_station_geometry)
    return db_station_geometry


# 5. DELETE a station_geometry
@router.delete("/{station_geometry_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_station_geometry(station_geometry_id: int, session: Session = Depends(get_session)) -> None:
    station_geometry = session.get(StationGeometry, station_geometry_id)
    if not station_geometry:
        raise HTTPException(status_code=404, detail="StationGeometry not found")

    session.delete(station_geometry)
    session.commit()
