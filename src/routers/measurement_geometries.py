from typing import cast, List, Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy import case, func, select as sa_select
from sqlmodel import Session, select
from sqlmodel.sql.expression import SelectOfScalar, col  # Import the type wrapper

import uuid
from database import get_session
from models.measurement_geometries import MeasurementGeometry, MeasurementGeometryCreate, MeasurementGeometryUpdate, \
    MeasurementGeometryReadWithGeoJSON, MeasurementGeometryRead

router = APIRouter(prefix="/measurement_geometries", tags=["MeasurementGeometries"])


# CREATE a new measurement_geometry
@router.post("/", response_model=MeasurementGeometry, status_code=status.HTTP_201_CREATED)
def create_measurement_geometry(measurement_geometry: MeasurementGeometryCreate,
                            session: Session = Depends(get_session)) -> MeasurementGeometry:
    # Convert the clean schema payload into the real DB Table format
    db_measurement_geometry = MeasurementGeometry.model_validate(measurement_geometry)
    session.add(db_measurement_geometry)
    session.commit()
    session.refresh(db_measurement_geometry)

    # Returns the created hero, which now safely includes the database-generated ID
    return db_measurement_geometry


# READ all measurement_geometries (with simple pagination limits)
@router.get("/", response_model=list[MeasurementGeometryRead])
def read_measurement_geometries(offset: int = 0, limit: int = 100, session: Session = Depends(get_session)):
    statement = sa_select(
        MeasurementGeometry.id,
        MeasurementGeometry.uuid,
        MeasurementGeometry.measurement_id,
        MeasurementGeometry.remarks,
        MeasurementGeometry.created,
        MeasurementGeometry.modified
    ).offset(offset).limit(limit)
    measurement_geometries = session.exec(statement).all()
    return measurement_geometries


# 2. Map Endpoint (For Leaflet - supports optional bbox and optional meter tolerance)
@router.get("/map", response_model=List[MeasurementGeometryReadWithGeoJSON])
def get_measurement_geometries_for_map(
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
        measurement_id: Optional[int] = Query(
            default=None, description="Optional filter by measurement ID"
        ),
        session: Session = Depends(get_session),
) -> List[MeasurementGeometryReadWithGeoJSON]:
    # 1. Apply optional simplification in EPSG:25830 (meters) before transforming to 4326
    geom_expr = case(
        (
            func.ST_NPoints(MeasurementGeometry.geometry) > 10,
            func.ST_SimplifyPreserveTopology(MeasurementGeometry.geometry, tolerance),
        ),
        else_=MeasurementGeometry.geometry,
    )

    geojson_expr = func.ST_AsGeoJSON(func.ST_Transform(geom_expr, 4326)).label(
        "geojson"
    )

    statement = sa_select(
        MeasurementGeometry.id,
        MeasurementGeometry.uuid,
        MeasurementGeometry.measurement_id,
        MeasurementGeometry.remarks,
        MeasurementGeometry.created,
        MeasurementGeometry.modified,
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
            func.ST_Intersects(MeasurementGeometry.geometry, bbox_25830)
        )

    if measurement_id is not None:
        statement = statement.where(col(MeasurementGeometry.measurement_id) == measurement_id)

    rows = session.exec(statement).all()
    return [MeasurementGeometryReadWithGeoJSON.model_validate(row) for row in rows]


# READ a single measurement_geometry by ID
@router.get("/{measurement_geometry_id}", response_model=MeasurementGeometryReadWithGeoJSON)
def read_measurement_geometry(measurement_geometry_id: int,
                          session: Session = Depends(get_session)) -> MeasurementGeometryReadWithGeoJSON:
    # Select metadata columns + transform geom from 25830 to 4326 and output as GeoJSON string
    statement = sa_select(
        MeasurementGeometry.id,
        MeasurementGeometry.uuid,
        MeasurementGeometry.measurement_id,
        MeasurementGeometry.remarks,
        MeasurementGeometry.created,
        MeasurementGeometry.modified,
        func.ST_AsGeoJSON(func.ST_Transform(MeasurementGeometry.geometry, 4326)).label(
            "geojson"
        ),
    ).where(col(MeasurementGeometry.id) == measurement_geometry_id)

    result = session.exec(statement).first()
    if not result:
        raise HTTPException(status_code=404, detail="Measurement geometry not found")

    return MeasurementGeometryReadWithGeoJSON.model_validate(result)


# READ a single measurement_geometry by uuid
@router.get("/uuid/{measurement_geometry_uuid}", response_model=MeasurementGeometry)
def read_measurement_geometry_by_uuid(measurement_geometry_uuid: uuid.UUID,
                                  session: Session = Depends(get_session)) -> MeasurementGeometry:
    # 1. Build the select statement filtering by the unique field
    statement: SelectOfScalar[MeasurementGeometry] = cast(
        SelectOfScalar[MeasurementGeometry],
        select(MeasurementGeometry).where(col(MeasurementGeometry.uuid) == measurement_geometry_uuid)
    )

    # 2. Execute the statement and get the first result or None
    measurement_geometry = session.exec(statement).first()
    if not measurement_geometry:
        raise HTTPException(status_code=404, detail="MeasurementGeometry not found")
    return measurement_geometry


# GET multiple measurement_geometry by measurement_id
@router.get("/measurement/{measurement_id}", response_model=list[MeasurementGeometryRead])
def read_measurement_geometries_by_measurement_id(measurement_id: int, offset: int = 0, limit: int = 100,
                                          session: Session = Depends(get_session)) -> list[
    MeasurementGeometryRead]:
    # 1. Build the select statement filtering by the foreign key
    statement = sa_select(
        MeasurementGeometry.id,
        MeasurementGeometry.uuid,
        MeasurementGeometry.measurement_id,
        MeasurementGeometry.remarks,
        MeasurementGeometry.created,
        MeasurementGeometry.modified
    ).where(col(MeasurementGeometry.measurement_id) == measurement_id).offset(offset).limit(limit)

    # 2. Execute the statement and get the first result or None
    measurement_geometries = session.exec(statement)
    if not measurement_geometries:
        raise HTTPException(status_code=404, detail="MeasurementGeometry for Measurement Id not found")
    return list(measurement_geometries)


# PATCH/UPDATE an existing measurement_geometry
# Swagger UI will display a dynamic payload with NO ID field included.
@router.patch("/{measurement_geometry_id}", response_model=MeasurementGeometry)
def update_measurement_geometry(measurement_geometry_id: int, updated_data: MeasurementGeometryUpdate,
                            session: Session = Depends(get_session)):
    # Look up the existing record in Postgres
    db_measurement_geometry = session.get(MeasurementGeometry, measurement_geometry_id)
    if not db_measurement_geometry:
        raise HTTPException(status_code=404, detail="MeasurementGeometry not found")

    # Extract only the data sent by the client, ignoring empty/unset values
    update_data = updated_data.model_dump(exclude_unset=True)

    # Merge the updated attributes onto our existing database record object
    for key, value in update_data.items():
        setattr(db_measurement_geometry, key, value)

    session.add(db_measurement_geometry)
    session.commit()
    session.refresh(db_measurement_geometry)
    return db_measurement_geometry


# 5. DELETE a measurement_geometry
@router.delete("/{measurement_geometry_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_measurement_geometry(measurement_geometry_id: int, session: Session = Depends(get_session)) -> None:
    measurement_geometry = session.get(MeasurementGeometry, measurement_geometry_id)
    if not measurement_geometry:
        raise HTTPException(status_code=404, detail="MeasurementGeometry not found")

    session.delete(measurement_geometry)
    session.commit()
