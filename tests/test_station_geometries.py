import json
import uuid

from conftest import test_client

from data.station_geometries_test_data import test_station_geometries_json


def test_create_station_geometry(test_client, sample_station_geometry):
    payload = test_station_geometries_json[0].copy()
    payload["uuid"] = payload["uuid"].replace('a', '0')
    response = test_client.post("/station_geometries/", json=payload)
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["uuid"] is not None
    first_station_id = response.json()["id"]

    second_station = test_station_geometries_json[1].copy()
    second_station.pop("uuid")
    second_response = test_client.post(f"/station_geometries/", json=second_station)
    assert second_response.status_code == 201
    assert "id" in second_response.json()
    assert second_response.json()["uuid"] is not None
    assert second_response.json()["id"] > first_station_id
    assert second_response.json()["created"] == second_response.json()["modified"]
    assert second_response.json()["created"] > response.json()["created"]


def test_create_station_geometry_without_uuid_should_generate_uuid(test_client, sample_station):
    payload = test_station_geometries_json[0].copy()
    payload.pop("uuid")
    response = test_client.post("/station_geometries/", json=payload)
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["uuid"] is not None


def test_create_station_geometry_with_existing_uuid_should_fail(test_client, sample_station_geometry):
    payload = test_station_geometries_json[0].copy()
    assert payload["uuid"] is not None
    payload["remarks"] = "Existing uuid station geometry should fail"
    response = test_client.post("/station_geometries/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("uuid")


def test_create_station_geometry_with_not_existing_station_id_should_fail(test_client, sample_station):
    payload = test_station_geometries_json[0].copy()
    payload["station_id"] = 0
    payload.pop("uuid")
    payload["remarks"] = "Station geometry with wrong station"
    response = test_client.post("/station_geometries/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("station_id")


def test_read_station_geometries(test_client, sample_station_geometry):
    response = test_client.get(f"/station_geometries/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_read_single_station_geometry_by_id(test_client, sample_station_geometry):
    # Get one station
    get_all_response = test_client.get("/station_geometries/")
    assert get_all_response.status_code == 200
    station_geometry_id = get_all_response.json()[0]["id"]

    response = test_client.get(f"/station_geometries/{station_geometry_id}")
    assert response.status_code == 200
    assert response.json()["id"] == station_geometry_id


def test_read_single_station_geometry_by_uuid(test_client, sample_station_geometry):
    # Get one station
    get_all_response = test_client.get("/station_geometries/")
    assert get_all_response.status_code == 200
    station_geometry_uuid = get_all_response.json()[0]["uuid"]

    response = test_client.get(f"/station_geometries/uuid/{station_geometry_uuid}")
    assert response.status_code == 200
    assert response.json()["uuid"] == station_geometry_uuid


def test_read_multiple_station_geometries_by_station_id(test_client, sample_station_geometry):
    # Get one station
    get_all_response = test_client.get("/station_geometries/")
    assert get_all_response.status_code == 200
    station_id = get_all_response.json()[0]["station_id"]

    response = test_client.get(f"/station_geometries/station/{station_id}")
    assert response.status_code == 200
    assert len(response.json()) >= 1
    assert response.json()[0]["station_id"] == station_id


def test_update_station_geometry(test_client, sample_station_geometry):
    # Get one station
    get_all_response = test_client.get("/station_geometries/")
    assert get_all_response.status_code == 200
    station_geometry_id = get_all_response.json()[0]["id"]

    updated_remarks = "Updated Station Geometry"
    updated_payload = {"remarks": updated_remarks}
    response = test_client.patch(f"/station_geometries/{station_geometry_id}", json=updated_payload)
    assert response.status_code in (200, 202)
    assert response.json()["remarks"] == updated_remarks


def test_delete_station_geometry(test_client, sample_station_geometry):
    # Create a new station geometry
    payload = test_station_geometries_json[0].copy()
    payload.pop("uuid")
    create_response = test_client.post(f"/station_geometries/", json=payload)
    assert create_response.status_code == 201
    station_geometry_id = create_response.json()["id"]

    response = test_client.delete(f"/station_geometries/{station_geometry_id}")
    assert response.status_code in (200, 204)
