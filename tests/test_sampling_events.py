import json

from conftest import test_client

from data.sampling_events_test_data import test_sampling_events_json


def test_create_sampling_event(test_client, sample_sampling_event):
    payload = test_sampling_events_json[0].copy()
    payload["sampling_code"] = "TEST_SAMPLING_CODE_CREATE"
    response = test_client.post("/sampling_events/", json=payload)
    assert response.status_code == 201, (
        f"Expected status code 201, but got: {response.status_code}: {response.content}"
    )
    assert "id" in response.json()
    assert response.json()["sampling_code"] == payload["sampling_code"]
    first_sampling_event_id = response.json()["id"]

    second_sampling = test_sampling_events_json[1].copy()
    second_sampling["sampling_code"] = "TEST_SAMPLING_CODE_CREATE_SECOND"
    second_response = test_client.post(f"/sampling_events/", json=second_sampling)
    assert second_response.status_code == 201
    assert "id" in second_response.json()
    assert second_response.json()["id"] > first_sampling_event_id

    assert second_response.json()["created"] == second_response.json()["modified"]
    assert second_response.json()["created"] > response.json()["created"]


def test_create_sampling_event_with_extra_field_should_fail(test_client, sample_sampling_event):
    payload = test_sampling_events_json[0].copy()
    # field not present in schema
    payload["extra_field"] = "wrong"
    payload["sampling_code"] = "TEST_SAMPLING_WRONG_FIELD"
    response = test_client.post("/sampling_events/", json=payload)
    assert response.status_code == 422
    detail = str(json.loads(response.content)["detail"])
    assert detail.find("extra_field") != -1, (
        f"Expected error message to contain 'extra_field', but got: {detail}"
    )


def test_create_sampling_event_with_existing_code_and_same_campaign_should_fail(test_client, sample_sampling_event):
    payload = test_sampling_events_json[0].copy()
    response = test_client.post("/sampling_events/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("sampling_code")


def test_create_sampling_event_with_existing_code_but_different_campaign_should_succeed(test_client, sample_sampling_event):
    payload = test_sampling_events_json[2].copy()
    payload["sampling_code"] = sample_sampling_event[0].sampling_code
    response = test_client.post("/sampling_events/", json=payload)
    assert response.status_code == 201


def test_create_sampling_event_with_not_existing_campaign_id_should_fail(test_client, sample_sampling_event):
    payload = test_sampling_events_json[0].copy()
    payload["campaign_id"] = 0
    payload["sampling_code"] = "TEST_SAMPLING_CODE_ZERO_CAMPAIGN_ID"
    response = test_client.post("/sampling_events/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("campaign_events")


def test_create_sampling_event_with_not_existing_habitat_code_should_fail(test_client, sample_sampling_event):
    payload = test_sampling_events_json[0].copy()
    # habitat code not present in campaign event 1
    payload["habitat_code"] = "8330"
    payload["sampling_code"] = "TEST_SAMPLING_WRONG_HABITAT"
    response = test_client.post("/sampling_events/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("habitat")


def test_read_sampling_events(test_client, sample_sampling_event):
    response = test_client.get(f"/sampling_events/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_read_single_sampling_event_by_id(test_client, sample_sampling_event):
    # Get one sampling_event
    get_all_response = test_client.get("/sampling_events/")
    assert get_all_response.status_code == 200
    sampling_event_id = get_all_response.json()[0]["id"]

    response = test_client.get(f"/sampling_events/{sampling_event_id}")
    assert response.status_code == 200
    assert response.json()["id"] == sampling_event_id


def test_read_single_sampling_event_by_code(test_client, sample_sampling_event):
    # Get one sampling_event
    sampling_code = test_sampling_events_json[1]["sampling_code"]
    sampling_remarks = test_sampling_events_json[1]["sampling_remarks"]

    response = test_client.get(f"/sampling_events/code/{sampling_code}")
    assert response.status_code == 200
    assert response.json()["sampling_code"] == sampling_code
    assert response.json()["sampling_remarks"] == sampling_remarks


def test_update_sampling_event(test_client, sample_sampling_event):
    # Get one sampling_event
    get_all_response = test_client.get("/sampling_events/")
    assert get_all_response.status_code == 200
    sampling_event_id = get_all_response.json()[0]["id"]

    update_remarks = "Updated sampling Event"
    updated_payload = {"sampling_remarks": update_remarks}
    response = test_client.patch(f"/sampling_events/{sampling_event_id}", json=updated_payload)
    assert response.status_code in (200, 202)
    assert response.json()["sampling_remarks"] == update_remarks


def test_delete_sampling_event(test_client, sample_sampling_event):
    # Get one sampling_event
    get_all_response = test_client.get("/sampling_events/")
    assert get_all_response.status_code == 200
    sampling_event_id = get_all_response.json()[0]["id"]

    response = test_client.delete(f"/sampling_events/{sampling_event_id}")
    assert response.status_code in (200, 204)
