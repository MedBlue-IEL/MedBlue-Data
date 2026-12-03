import pytest
from sqlmodel import select

from data.campaign_events_test_data import get_test_campaign_events_objects
from data.projects_test_data import get_test_projects_objects
from data.stations_test_data import get_test_stations_objects
from models.campaign_events import CampaignEvent
from models.projects import Project
from models.stations import Station


@pytest.fixture(name="sample_project", scope="session")
def sample_project_fixture(db) -> list[Project]:
    projects = []
    for project in get_test_projects_objects():
        # Build the select statement filtering by the unique field
        existing = db.exec(
            select(Project).where(
                Project.project_code == project.project_code
            )
        ).first()
        if existing:
            projects += [existing.model_copy(deep=True)]
        else:
            # Create the project if it doesn't exist
            db.add(project)
            db.commit()
            db.refresh(project)
            projects += [project.model_copy(deep=True)]
    return projects


@pytest.fixture(name="sample_campaign_event", scope="session")
def sample_campaign_event_fixture(db, sample_project) -> list[CampaignEvent]:
    campaign_events = []
    project_index = 0
    for campaign_event in get_test_campaign_events_objects():
        # Set the project_id to one project in the list
        campaign_event.project_id = sample_project[project_index % len(sample_project)].id
        project_index += 1
        # Build the select statement filtering by the unique field
        existing = db.exec(
            select(CampaignEvent).where(
                CampaignEvent.campaign_code == campaign_event.campaign_code
            )
        ).first()
        if existing:
            campaign_events += [existing.model_copy(deep=True)]
        else:
            # Create the object if it doesn't exist
            db.add(campaign_event)
            db.commit()
            db.refresh(campaign_event)
            campaign_events += [campaign_event.model_copy(deep=True)]
    return campaign_events


@pytest.fixture(name="sample_station", scope="session")
def sample_station_fixture(db) -> list[Station]:
    stations = []
    for station in get_test_stations_objects():
        # Build the select statement filtering by the unique field
        existing = db.exec(
            select(Station).where(
                Station.station_code == station.station_code
            )
        ).first()
        if existing:
            station += [existing.model_copy(deep=True)]
        else:
            # Create the project if it doesn't exist
            db.add(station)
            db.commit()
            db.refresh(station)
            stations += [station.model_copy(deep=True)]
    return stations

