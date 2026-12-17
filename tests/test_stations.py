import json

from conftest import test_client

from data.stations_test_data import test_stations_json

create_station_code = "TEST_STATION_CODE_CREATE"
create_station_name = "Create test station"


def test_create_station(test_client, sample_station):
    payload = test_stations_json[0].copy()
    payload["station_code"] = create_station_code
    payload["station_name"] = create_station_name
    response = test_client.post("/stations/", json=payload)
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["station_code"] == payload["station_code"]
    first_station_id = response.json()["id"]

    second_station = test_stations_json[1].copy()
    second_station["station_code"] = "TEST_STATION_CODE_CREATE_2"
    second_station["station_name"] = "Create test station 2"
    second_response = test_client.post(f"/stations/", json=second_station)
    assert second_response.status_code == 201
    assert "id" in second_response.json()
    assert second_response.json()["id"] > first_station_id
    assert second_response.json()["created"] == second_response.json()["modified"]
    assert second_response.json()["created"] > response.json()["created"]


def test_create_station_with_existing_code_should_fail(test_client, sample_station):
    payload = test_stations_json[0].copy()
    payload["station_code"] = sample_station[0].station_code
    payload["station_name"] = "Existing code station should fail"
    response = test_client.post("/stations/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("station_code")


def test_create_station_with_existing_name_should_fail(test_client, sample_station):
    payload = test_stations_json[0].copy()
    payload["station_code"] = "TEST_STATION_CODE_CREATE_3"
    payload["station_name"] = sample_station[0].station_name
    response = test_client.post("/stations/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("station_name")


def test_create_station_with_not_existing_municipality_id_should_fail(test_client, sample_station):
    payload = test_stations_json[0].copy()
    payload["municipality_id"] = 0
    payload["station_code"] = "TEST_STATION_WRONG_MUNICIPALITY"
    payload["station_name"] = "Station with wrong municipality"
    response = test_client.post("/stations/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("municipality_id")


def test_read_stations(test_client, sample_station):
    response = test_client.get(f"/stations/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_read_single_station_by_id(test_client, sample_station):
    # Get one station
    get_all_response = test_client.get("/stations/")
    assert get_all_response.status_code == 200
    station_id = get_all_response.json()[0]["id"]

    response = test_client.get(f"/stations/{station_id}")
    assert response.status_code == 200
    assert response.json()["id"] == station_id


def test_read_single_station_by_code(test_client, sample_station):
    response = test_client.get(f"/stations/code/{create_station_code}")
    assert response.status_code == 200
    assert response.json()["station_code"] == create_station_code


def test_update_station(test_client, sample_station):
    # Get one station
    get_by_code_response = test_client.get(f"/stations/code/{create_station_code}")
    assert get_by_code_response.status_code == 200
    station_id = get_by_code_response.json()["id"]

    updated_payload = {"station_name": "Updated Project"}
    response = test_client.patch(f"/stations/{station_id}", json=updated_payload)
    assert response.status_code in (200, 202)
    assert response.json()["station_name"] == "Updated Project"


def test_delete_station(test_client, sample_station):
    payload = test_stations_json[0].copy()
    payload["station_code"] = "TEST_STATION_CODE_DELETE"
    payload["station_name"] = "Station to delete"
    response = test_client.post("/stations/", json=payload)
    assert response.status_code == 201
    station_id = response.json()["id"]

    response = test_client.delete(f"/stations/{station_id}")
    assert response.status_code in (200, 204)
