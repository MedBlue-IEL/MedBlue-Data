import json
from datetime import datetime
from typing import Any, Optional
from geoalchemy2 import Geometry
from sqlmodel import Column, Field, SQLModel
from sqlalchemy import DateTime, func, text
from geoalchemy2.shape import to_shape
from pydantic import BaseModel, field_validator, ConfigDict
from shapely.geometry import mapping
from uuid import UUID, uuid4

import os
import sys

sys.path.insert(0, os.path.realpath(os.path.join(os.path.dirname(__file__), '..')))  # Add project root to sys.path


# Shared fields
class MeasurementGeometryBase(SQLModel):
    model_config = ConfigDict(extra="forbid")

    measurement_id: int = Field(default=None, index=True, foreign_key="measurement.id")
    uuid: UUID = Field(
        default_factory=uuid4,
        sa_column_kwargs={"server_default": text("gen_random_uuid()")},
        index=True,
        unique=True,
    )
    remarks: str | None = Field(index=False, unique=False, max_length=255)


# Includes database-specific logic and fields
class MeasurementGeometry(MeasurementGeometryBase, table=True):
    __tablename__ = "measurement_geometry"
    geometry: Any | None = Field(default=None,
                                 sa_column=Column(Geometry(geometry_type="GEOMETRY", srid=25830, spatial_index=True)))
    id: int | None = Field(default=None, primary_key=True)
    created: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"server_default": func.now()},
        nullable=False,
    )
    modified: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"onupdate": func.now(), "server_default": func.now()},
    )


class MeasurementGeometryRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    measurement_id: int
    uuid: Optional[UUID] = None
    remarks: Optional[str] = None
    created: datetime
    modified: datetime


class MeasurementGeometryReadWithGeoJSON(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    measurement_id: int
    uuid: Optional[UUID] = None
    remarks: Optional[str] = None
    created: datetime
    modified: datetime
    geojson: dict[str, Any]

    @field_validator("geojson", mode="before")
    @classmethod
    def convert_geom_to_geojson(cls, v: Any) -> dict[str, Any]:
        if v is None:
            return {}
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            return json.loads(v)
        shape = to_shape(v)
        return mapping(shape)


# Exactly what shows up in Swagger POST documentation (No ID!)
class MeasurementGeometryCreate(MeasurementGeometryBase):
    pass


# For incoming PATCH/PUT payloads (All fields optional, No ID)
class MeasurementGeometryUpdate(SQLModel):
    measurement_id: int | None = None
    geometry: Any | None = None
    uuid: UUID | None = None
    remarks: str | None = None
