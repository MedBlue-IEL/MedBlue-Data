import pytest
from sqlmodel import select

from data.campaign_events_test_data import get_test_campaign_events_objects
from data.occurrences_test_data import get_test_occurrences_objects
from data.projects_test_data import get_test_projects_objects
from data.sampling_events_test_data import get_test_sampling_events_objects
from data.station_geometries_test_data import get_test_station_geometries_objects
from data.stations_test_data import get_test_stations_objects
from models.campaign_events import CampaignEvent
from models.occurrences import Occurrence
from models.projects import Project
from models.sampling_events import SamplingEvent
from models.station_geometries import StationGeometry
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
    for campaign_event in get_test_campaign_events_objects():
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


@pytest.fixture(name="sample_station_geometry", scope="session")
def sample_station_geometry_fixture(db, sample_station) -> list[StationGeometry]:
    station_geometries = []
    for station_geometry in get_test_station_geometries_objects():
        # Build the select statement filtering by the unique field
        existing = db.exec(
            select(StationGeometry).where(
                StationGeometry.uuid == station_geometry.uuid
            )
        ).first()
        if existing:
            station_geometries += [existing.model_copy(deep=True)]
        else:
            # Create the project if it doesn't exist
            db.add(station_geometry)
            db.commit()
            db.refresh(station_geometry)
            station_geometries += [station_geometry.model_copy(deep=True)]
    return station_geometries


@pytest.fixture(name="sample_sampling_event", scope="session")
def sample_sampling_event_fixture(db, sample_station_geometry, sample_campaign_event) -> list[SamplingEvent]:
    sampling_events = []
    for sampling_event in get_test_sampling_events_objects():
        # Build the select statement filtering by the unique field
        existing = db.exec(
            select(SamplingEvent).where(
                SamplingEvent.sampling_code == sampling_event.sampling_code
            )
        ).first()
        if existing:
            sampling_events += [existing.model_copy(deep=True)]
        else:
            # Create the object if it doesn't exist
            db.add(sampling_event)
            db.commit()
            db.refresh(sampling_event)
            sampling_events += [sampling_event.model_copy(deep=True)]
    return sampling_events

@pytest.fixture(name="sample_occurrence", scope="session")
def sample_occurrence_fixture(db, sample_sampling_event) -> list[Occurrence]:
    occurrences = []
    for occurrence in get_test_occurrences_objects():
        # Build the select statement filtering by the unique field
        existing = db.exec(
            select(Occurrence).where(
                Occurrence.occurrence_code == occurrence.occurrence_code
            )
        ).first()
        if existing:
            occurrences += [existing.model_copy(deep=True)]
        else:
            # Create the object if it doesn't exist
            db.add(occurrence)
            db.commit()
            db.refresh(occurrence)
            occurrences += [occurrence.model_copy(deep=True)]
    return occurrences