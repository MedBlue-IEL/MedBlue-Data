import json

from conftest import test_client

from data.occurrences_test_data import test_occurrences_json


def test_create_occurrence(test_client, sample_occurrence):
    payload = test_occurrences_json[0].copy()
    payload["occurrence_code"] = "TEST_OCCURRENCE_CODE_CREATE"
    response = test_client.post("/occurrences/", json=payload)
    assert response.status_code == 201, (
        f"Expected status code 201, but got: {response.status_code}: {response.content}"
    )
    assert "id" in response.json()
    assert response.json()["occurrence_code"] == payload["occurrence_code"]
    first_occurrence_id = response.json()["id"]

    second_occurrence = test_occurrences_json[1].copy()
    second_occurrence["occurrence_code"] = "TEST_OCCURRENCE_CODE_CREATE_SECOND"
    second_response = test_client.post(f"/occurrences/", json=second_occurrence)
    assert second_response.status_code == 201
    assert "id" in second_response.json()
    assert second_response.json()["id"] > first_occurrence_id

    assert second_response.json()["created"] == second_response.json()["modified"]
    assert second_response.json()["created"] > response.json()["created"]


def test_create_occurrence_with_extra_field_should_fail(test_client, sample_occurrence):
    payload = test_occurrences_json[0].copy()
    # field not present in schema
    payload["extra_field"] = "wrong"
    payload["occurrence_code"] = "TEST_OCCURRENCE_WRONG_FIELD"
    response = test_client.post("/occurrences/", json=payload)
    assert response.status_code == 422
    detail = str(json.loads(response.content)["detail"])
    assert detail.find("extra_field") != -1, (
        f"Expected error message to contain 'extra_field', but got: {detail}"
    )


def test_create_occurrence_with_existing_code_and_same_sampling_should_fail(test_client, sample_occurrence):
    payload = test_occurrences_json[0].copy()
    response = test_client.post("/occurrences/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("occurrence_code")


def test_create_occurrence_with_existing_code_but_different_sampling_should_succeed(test_client, sample_occurrence):
    payload = test_occurrences_json[2].copy()
    payload["occurrence_code"] = sample_occurrence[0].occurrence_code
    response = test_client.post("/occurrences/", json=payload)
    assert response.status_code == 201


def test_create_occurrence_with_not_existing_sampling_id_should_fail(test_client, sample_occurrence):
    payload = test_occurrences_json[0].copy()
    payload["sampling_id"] = 0
    payload["occurrence_code"] = "TEST_OCCURRENCE_CODE_ZERO_CAMPAIGN_ID"
    response = test_client.post("/occurrences/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("sampling_id")



def test_read_occurrences(test_client, sample_occurrence):
    response = test_client.get(f"/occurrences/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_read_single_occurrence_by_id(test_client, sample_occurrence):
    # Get one occurrence
    get_all_response = test_client.get("/occurrences/")
    assert get_all_response.status_code == 200
    occurrence_id = get_all_response.json()[0]["id"]

    response = test_client.get(f"/occurrences/{occurrence_id}")
    assert response.status_code == 200
    assert response.json()["id"] == occurrence_id


def test_read_single_occurrence_by_code(test_client, sample_occurrence):
    # Get one occurrence
    occurrence_code = test_occurrences_json[1]["occurrence_code"]
    occurrence_remarks = test_occurrences_json[1]["occurrence_remarks"]

    response = test_client.get(f"/occurrences/code/{occurrence_code}")
    assert response.status_code == 200
    assert response.json()["occurrence_code"] == occurrence_code
    assert response.json()["occurrence_remarks"] == occurrence_remarks


def test_update_occurrence(test_client, sample_occurrence):
    # Get one occurrence
    get_all_response = test_client.get("/occurrences/")
    assert get_all_response.status_code == 200
    occurrence_id = get_all_response.json()[0]["id"]

    update_remarks = "Updated occurrence Event"
    updated_payload = {"occurrence_remarks": update_remarks}
    response = test_client.patch(f"/occurrences/{occurrence_id}", json=updated_payload)
    assert response.status_code in (200, 202)
    assert response.json()["occurrence_remarks"] == update_remarks


def test_delete_occurrence(test_client, sample_occurrence):
    # Get one occurrence
    get_all_response = test_client.get("/occurrences/")
    assert get_all_response.status_code == 200
    occurrence_id = get_all_response.json()[0]["id"]

    response = test_client.delete(f"/occurrences/{occurrence_id}")
    assert response.status_code in (200, 204)
