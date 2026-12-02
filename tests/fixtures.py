from typing import cast

import pytest
from sqlmodel import select
from sqlmodel.sql.expression import SelectOfScalar, col  # Import the type wrapper

from commons.util import generate_clean_code
from data.projects_test_data import get_test_projects_objects
from models.projects import Project


@pytest.fixture(name="sample_project", scope="session")
def sample_project_fixture(db) -> list[Project]:
    projects = []
    for project in get_test_projects_objects():
        # Check if project code already exists
        clean_code = generate_clean_code(project.project_code)
        # Build the select statement filtering by the unique field
        existing = db.exec(
            select(Project).where(
                Project.project_code == project.project_code
            )
        ).first()
        if existing:
            projects += [existing]
        else:
            # Create the project if it doesn't exist
            db.add(project)
            db.commit()
            db.refresh(project)
            projects += [project]
    return projects
