from models.projects import Project

test_projects_json = [
    {
        "project_code": "TEST_PROJECT_CODE_01",
        "project_name": "Proyecto 01 IEL",
        "start_date": "2024-01-01T12:56:14.185Z",
        "end_date": "2026-12-31T12:56:14.185Z",
        "responsible_institution": "IEL",
        "project_manager": "Alejandro",
        "funding_source": "Ministerio de Medioambiente",
        "rights_holder": "IEL",
        "project_remarks": "Proyecto mediambiental para la prueba (2024-2026)"
    },
    {
        "project_code": "TEST_PROJECT_CODE_02",
        "project_name": "Proyecto 02 UA",
        "start_date": "2020-01-01T13:56:14.185Z",
        "end_date": "2024-12-31T13:56:14.185Z",
        "responsible_institution": "UA",
        "project_manager": "Lucia",
        "funding_source": "MIT",
        "rights_holder": "IEL",
        "project_remarks": "Proyecto de análisis de impacto ambiental(2020-2024)"
    },
]

test_projects_objects = [Project.model_validate(project) for project in test_projects_json]

def get_test_projects_json():
    return test_projects_json

def get_test_projects_objects():
    return test_projects_objects