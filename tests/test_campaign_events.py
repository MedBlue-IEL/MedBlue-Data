import json

from conftest import test_client

from data.campaign_events_test_data import test_campaign_events_json


def test_create_campaign_event(test_client, sample_campaign_event):
    payload = test_campaign_events_json[0].copy()
    payload["campaign_code"] = "TEST_CAMPAIGN_CODE_CREATE"
    response = test_client.post("/campaign_events/", json=payload)
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["campaign_code"] == payload["campaign_code"]
    first_campaign_event_id = response.json()["id"]

    second_campaign = test_campaign_events_json[1].copy()
    second_campaign["campaign_code"] = "TEST_CAMPAIGN_CODE_CREATE_SECOND"
    second_response = test_client.post(f"/campaign_events/", json=second_campaign)
    assert second_response.status_code == 201
    assert "id" in second_response.json()
    assert second_response.json()["id"] > first_campaign_event_id

    assert second_response.json()["created"] == second_response.json()["modified"]
    assert second_response.json()["created"] > response.json()["created"]


def test_create_campaign_event_with_existing_code_should_fail(test_client, sample_campaign_event):
    payload = test_campaign_events_json[0].copy()
    payload["project_id"] = sample_campaign_event[0].project_id
    payload["campaign_code"] = sample_campaign_event[0].campaign_code
    response = test_client.post("/campaign_events/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("campaign_event_code")


def test_create_campaign_event_with_not_existing_project_id_should_fail(test_client, sample_campaign_event):
    payload = test_campaign_events_json[0].copy()
    payload["project_id"] = 0
    payload["campaign_code"] = "TEST_CAMPAIGN_CODE_ZERO_PROJECT_ID"
    response = test_client.post("/campaign_events/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("project_id")


def test_create_campaign_event_with_not_existing_habitat_code_should_fail(test_client, sample_campaign_event):
    payload = test_campaign_events_json[0].copy()
    payload["project_id"] = sample_campaign_event[0].project_id
    payload["habitat_codes"] = ["0000"]
    payload["campaign_code"] = "TEST_CAMPAIGN_WRONG_HABITAT"
    response = test_client.post("/campaign_events/", json=payload)
    assert response.status_code == 422
    assert json.loads(response.content)["detail"].__contains__("habitat")


def test_read_campaign_events(test_client, sample_campaign_event):
    response = test_client.get(f"/campaign_events/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_read_single_campaign_event_by_id(test_client, sample_campaign_event):
    # Get one campaign_event
    get_all_response = test_client.get("/campaign_events/")
    assert get_all_response.status_code == 200
    campaign_event_id = get_all_response.json()[0]["id"]

    response = test_client.get(f"/campaign_events/{campaign_event_id}")
    assert response.status_code == 200
    assert response.json()["id"] == campaign_event_id


def test_read_single_campaign_event_by_code(test_client, sample_campaign_event):
    # Get one campaign_event
    campaign_code = test_campaign_events_json[1]["campaign_code"]
    campaign_remarks = test_campaign_events_json[1]["campaign_remarks"]

    response = test_client.get(f"/campaign_events/code/{campaign_code}")
    assert response.status_code == 200
    assert response.json()["campaign_code"] == campaign_code
    assert response.json()["campaign_remarks"] == campaign_remarks


def test_update_campaign_event(test_client, sample_campaign_event):
    # Get one campaign_event
    get_all_response = test_client.get("/campaign_events/")
    assert get_all_response.status_code == 200
    campaign_event_id = get_all_response.json()[0]["id"]

    update_remarks = "Updated Campaign Event"
    updated_payload = {"campaign_remarks": update_remarks}
    response = test_client.patch(f"/campaign_events/{campaign_event_id}", json=updated_payload)
    assert response.status_code in (200, 202)
    assert response.json()["campaign_remarks"] == update_remarks


def test_delete_campaign_event(test_client, sample_campaign_event):
    payload = test_campaign_events_json[0].copy()
    payload["campaign_code"] = "TEST_CAMPAIGN_CODE_DELETE"
    response = test_client.post("/campaign_events/", json=payload)
    campaign_event_id = response.json()["id"]

    response = test_client.delete(f"/campaign_events/{campaign_event_id}")
    assert response.status_code in (200, 204)
