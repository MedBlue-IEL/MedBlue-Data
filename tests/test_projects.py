from conftest import test_client

from data.projects_test_data import test_projects_json


def test_create_project(test_client):
    payload = test_projects_json[0]
    payload["project_code"] = "TEST_PROJECT_CODE_CREATE"
    payload["project_name"] = "Create test project"
    response = test_client.post("/projects/", json=payload)
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["project_code"] == payload["project_code"]
    first_project_id = response.json()["id"]

    response = test_client.post(f"/projects/", json=test_projects_json[1])
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["id"] > first_project_id


def test_read_projects(test_client, sample_project):
    response = test_client.get(f"/projects/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_read_single_project(test_client, sample_project):
    # Get one project
    get_all_response = test_client.get("/projects/")
    assert get_all_response.status_code == 200
    project_id = get_all_response.json()[0]["id"]

    response = test_client.get(f"/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["id"] == project_id


def test_update_project(test_client, sample_project):
    # Get one project
    get_all_response = test_client.get("/projects/")
    assert get_all_response.status_code == 200
    project_id = get_all_response.json()[0]["id"]

    updated_payload = {"project_name": "Updated Project"}
    response = test_client.patch(f"/projects/{project_id}", json=updated_payload)
    assert response.status_code in (200, 202)
    assert response.json()["project_name"] == "Updated Project"


def test_delete_project(test_client):
    # Get one project
    get_all_response = test_client.get("/projects/")
    assert get_all_response.status_code == 200
    project_id = get_all_response.json()[0]["id"]

    response = test_client.delete(f"/projects/{project_id}")
    assert response.status_code in (200, 204)
