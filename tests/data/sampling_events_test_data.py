from models.sampling_events import SamplingEvent

test_sampling_events_json = [

    {
        "sampling_code": "SAMPLING_EVENT_01",
        "campaign_id": 1,
        "habitat_code": "1170",
        "station_geometry_id": 1,
        "event_type": "Muestreo",
        "sampling_protocol": "Observación ad hoc",
        "sample_size_value": 5,
        "sample_size_unit": "cm2",
        "start_date": "2024-03-01T06:12:17.256Z",
        "end_date": "2024-10-31T16:32:17.256Z",
        "sampling_remarks": "Muestreo por observación para prueba"
    },
    {
        "sampling_code": "SAMPLING_EVENT_02",
        "campaign_id": 2,
        "habitat_code": "1170",
        "station_geometry_id": 2,
        "event_type": "Transecto",
        "sampling_protocol": "Protocolo por tramo",
        "sample_size_value": 10,
        "sample_size_unit": "cm",
        "start_date": "2025-02-01T10:12:17.256Z",
        "end_date": "2025-09-14T16:12:15.256Z",
        "sampling_remarks": "Transecto de 10 cm de largo"
    },
    {
        "sampling_code": "SAMPLING_EVENT_03",
        "campaign_id": 2,
        "habitat_code": "1180",
        "station_geometry_id": 3,
        "event_type": "Observación",
        "sampling_protocol": "Fotografía",
        "sample_size_value": 25,
        "sample_size_unit": "cm2",
        "start_date": "2026-01-24T16:12:17.256Z",
        "end_date": "2026-09-27T12:12:17.256Z",
        "sampling_remarks": "Fotos de muestreo para prueba"
    },
    {
        "sampling_code": "SAMPLING_EVENT_04",
        "campaign_id": 3,
        "habitat_code": "8330",
        "station_geometry_id": 4,
        "event_type": "Compilación",
        "sampling_protocol": "Recogida manual",
        "sample_size_value": 10000,
        "sample_size_unit": "m2",
        "start_date": "2021-02-01T16:12:17.256Z",
        "end_date": "2022-09-17T16:12:17.256Z",
        "sampling_remarks": "Recopilación manual de muestreo"
    }

]

test_sampling_events_objects = [SamplingEvent.model_validate(sampling) for sampling in test_sampling_events_json]


def get_test_sampling_events_json():
    return test_sampling_events_json


def get_test_sampling_events_objects():
    return test_sampling_events_objects
