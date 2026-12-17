from models.station_geometries import StationGeometry
from uuid import UUID

test_station_geometries_json = [
    {
        "station_id": 1,
        "uuid": "1fa85f64-5717-4562-b3fc-2c963f66afa6",
        "remarks": "First geometry segment for station Montgat"
    },
    {
        "station_id": 1,
        "uuid": "24c942a2-603d-4218-a306-d0654841627a",
        "remarks": "Second geometry segment for station Montgat"
    },
    {
        "station_id": 2,
        "uuid": "34e0a523-4a38-4210-8913-cfd7eaa1b599",
        "remarks": "Geometry segment for station La Cantera"
    },
    {
        "station_id": 3,
        "uuid": "47830a61-7669-4a69-aa3c-f2890bb3aced",
        "remarks": "Geometry segment for station Cabo Roig"
    }
]


def station_geometry_fix_uuid(station_geometry_json: dict) -> dict:
    station_geometry_with_uuid = station_geometry_json.copy()
    if  station_geometry_json.get('uuid') is not None:
        station_geometry_with_uuid['uuid'] = UUID(station_geometry_json['uuid'])
    elif 'uuid' in station_geometry_json.keys():
        station_geometry_with_uuid.pop('uuid')
    return station_geometry_with_uuid


test_station_geometries_objects = [
    StationGeometry.model_validate(station_geometry_fix_uuid(station_geometry)) for station_geometry in
    test_station_geometries_json]


def get_test_station_geometries_json():
    return test_station_geometries_json


def get_test_station_geometries_objects():
    return test_station_geometries_objects
