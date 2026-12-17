from models.stations import Station

test_stations_json = [
    {
        "station_code": "TEST_STATION_CODE_01",
        "station_name": "Estación 01 Montgat",
        "station_type": "Segmento",
        "municipality_id": 14,
        "locality": "Montgat",
        "location_remarks": "Estación mediambiental para la prueba situada en Montgat",
        "minimum_elevation_in_meters": 0,
        "maximum_elevation_in_meters": 0,
        "vertical_datum": "GRS80",
        "minimum_depth_in_meters": 0,
        "maximum_depth_in_meters": 0,
        "verbatim_coordinates": "31TDF399169-9-2",
        "verbatim_coordinate_system": "ETRS89 / UTM zone 30N",
        "verbatim_srs": "EPSG: 25830",
        "decimal_latitude": 41.4655235,
        "decimal_longitude": 2.2804971,
        "geodetic_datum": "EPSG: 4326",
        "coordinate_uncertainty_in_meters": 70.1,
        "coordinate_precision": 0.000001,
        "footprint_wtk": "LINESTRING(940971 4603829 941126 4603980)",
        "utm10x10km": "31TDF41",
        "utm1x1km": "31TDF399169",
        "footprint_srs": "EPSG: 25830",
        "georeferenced_by": "IEL",
        "georeferenced_date": "2026-12-01",
        "georeference_protocol": "unknown",
        "georeference_sources": "Línea de costa ICV 1:10000",
        "georeference_remarks": "Transformed with TerraLabs"
    },
    {
        "station_code": "TEST_STATION_CODE_02",
        "station_name": "Estación 02 La Cantera",
        "station_type": "Punto",
        "municipality_id": 80,
        "locality": "La Cantera",
        "location_remarks": "Estación mediambiental para la prueba situada en La Cantera en Tabarca",
        "minimum_elevation_in_meters": 0,
        "maximum_elevation_in_meters": 0,
        "vertical_datum": "GRS80",
        "minimum_depth_in_meters": 0,
        "maximum_depth_in_meters": 0,
        "verbatim_coordinates": "30SYH202027-2-1",
        "verbatim_coordinate_system": "ETRS89 / UTM zone 30N",
        "verbatim_srs": "EPSG: 25830",
        "decimal_latitude": 38.1671785,
        "decimal_longitude": -0.4863444,
        "geodetic_datum": "EPSG: 4326",
        "coordinate_uncertainty_in_meters": 70.1,
        "coordinate_precision": 0.000001,
        "footprint_wtk": "POINT(720207.154 4227350.161)",
        "utm10x10km": "30SYH22",
        "utm1x1km": "30SYH202027",
        "footprint_srs": "EPSG: 25830",
        "georeferenced_by": "IEL",
        "georeferenced_date": "2026-12-01",
        "georeference_protocol": "unknown",
        "georeference_sources": "Punto en la isla",
        "georeference_remarks": "Transformed with TerraLabs"
    },
    {
        "station_code": "TEST_STATION_CODE_03",
        "station_name": "Estación 03 Cabo Roig",
        "station_type": "Polígono",
        "municipality_id": 92,
        "locality": "Cabo Roig",
        "location_remarks": "Plataformas rocosas",
        "minimum_elevation_in_meters": 0,
        "maximum_elevation_in_meters": 0,
        "vertical_datum": "GRS80",
        "minimum_depth_in_meters": 0,
        "maximum_depth_in_meters": 0,
        "verbatim_coordinates": "30SYG0098-7-5",
        "verbatim_coordinate_system": "ETRS89 / UTM zone 30N",
        "verbatim_srs": "EPSG: 25830",
        "decimal_latitude": 37.910623,
        "decimal_longitude": -0.719815,
        "geodetic_datum": "EPSG: 4326",
        "coordinate_uncertainty_in_meters": 70.1,
        "coordinate_precision": 0.000001,
        "footprint_wtk": "POLYGON (700400 4198400, 700500 4198400, 700500 4198300, 700400 4198300)",
        "utm10x10km": "30SYG09",
        "utm1x1km": "30SYG0098",
        "footprint_srs": "EPSG: 25830",
        "georeferenced_by": "IEL",
        "georeferenced_date": "2026-03-01",
        "georeference_protocol": "unknown",
        "georeference_sources": "Cuadrícula UTM 1x1 Km del banco de datos de biodiversidad de la Comunitat Valenciana;",
        "georeference_remarks": "Transformed with TerraLabs"
    }
]

test_stations_objects = [Station.model_validate(station) for station in test_stations_json]


def get_test_stations_json():
    return test_stations_json


def get_test_stations_objects():
    return test_stations_objects
