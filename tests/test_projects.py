import json

from conftest import test_client

from data.projects_test_data import test_projects_json

create_project_code = "TEST_PROJECT_CODE_CREATE"
create_project_name = "Create test project"


def test_create_project(test_client, sample_project):
    payload = test_projects_json[0].copy()
    payload["project_code"] = create_project_code
    payload["project_name"] = create_project_name
    response = test_client.post("/projects/", json=payload)
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["project_code"] == payload["project_code"]
    first_project_id = response.json()["id"]

    second_project = test_projects_json[1].copy()
    second_project["project_code"] = "TEST_PROJECT_CODE_CREATE_2"
    second_project["project_name"] = "Create test project 2"
    second_response = test_client.post(f"/projects/", json=second_project)
    assert second_response.status_code == 201
    assert "id" in second_response.json()
    assert second_response.json()["id"] > first_project_id
    assert second_response.json()["created"] == second_response.json()["modified"]
    assert second_response.json()["created"] > response.json()["created"]


def test_create_project_with_existing_code_should_fail(test_client, sample_project):
    payload = test_projects_json[0].copy()
    payload["project_code"] = sample_project[0].project_code
    payload["project_name"] = "Existing code project should fail"
    response = test_client.post("/projects/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("project_code")


def test_create_project_with_existing_name_should_fail(test_client, sample_project):
    payload = test_projects_json[0].copy()
    payload["project_code"] = "TEST_PROJECT_CODE_CREATE_3"
    payload["project_name"] = sample_project[0].project_name
    response = test_client.post("/projects/", json=payload)
    assert response.status_code == 400
    assert json.loads(response.content)["detail"].__contains__("project_name")


def test_read_projects(test_client, sample_project):
    response = test_client.get(f"/projects/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_read_single_project_by_id(test_client, sample_project):
    # Get one project
    get_all_response = test_client.get("/projects/")
    assert get_all_response.status_code == 200
    project_id = get_all_response.json()[0]["id"]

    response = test_client.get(f"/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["id"] == project_id


def test_read_single_project_by_code(test_client, sample_project):
    response = test_client.get(f"/projects/code/{create_project_code}")
    assert response.status_code == 200
    assert response.json()["project_code"] == create_project_code
    assert response.json()["project_name"] == create_project_name


def test_update_project(test_client, sample_project):
    # Get one project
    get_by_code_response = test_client.get(f"/projects/code/{create_project_code}")
    assert get_by_code_response.status_code == 200
    project_id = get_by_code_response.json()["id"]

    updated_payload = {"project_name": "Updated Project"}
    response = test_client.patch(f"/projects/{project_id}", json=updated_payload)
    assert response.status_code in (200, 202)
    assert response.json()["project_name"] == "Updated Project"


def test_delete_project(test_client, sample_project):
    # Get one project
    get_by_code_response = test_client.get(f"/projects/code/{create_project_code}")
    assert get_by_code_response.status_code == 200
    project_id = get_by_code_response.json()["id"]

    response = test_client.delete(f"/projects/{project_id}")
    assert response.status_code in (200, 204)
