from collections.abc import Generator
import os
from sqlmodel import Session, SQLModel, create_engine
from pathlib import Path
from dotenv import load_dotenv

from models import habitats, municipalities, carlit, species
from models import projects, stations, station_geometries
from models import campaign_events, sampling_events, measurements, occurrences, assets

from seeds.seed_habitats import seed_habitats_data
from seeds.seed_municipalities import seed_municipalities_data
from seeds.seed_carlit import seed_carlit_data
from seeds.seed_species import seed_species_data

# Locate the .env file in the parent folder
env_path = Path(__file__).resolve().parent.parent / ".env"
# Explicitly load the .env file into environment variables
# override=True ensures it replaces existing keys if needed
load_dotenv(dotenv_path=env_path, override=False)

# 💡 Use environment variables so you don't hardcode sensitive credentials!
DATABASE_URL = os.getenv("DATABASE_URL")

# Connects smoothly to PostgreSQL via the psycopg binary driver
engine = create_engine(DATABASE_URL, echo=True)


def create_db_and_tables() -> None:
    # Create tables
    print("Creating tables if they don't exist...")
    SQLModel.metadata.create_all(engine, checkfirst=True)
    print("Done")


def drop_db_and_tables() -> None:
    # 1. Force drop everything (handling foreign key constraints via CASCADE)
    print("WARNING: Dropping all tables from " + DATABASE_URL)
    with engine.begin() as connection:
        # SQLModel / SQLAlchemy drop_all does not always handle PostgreSQL cascade perfectly
        # We explicitly bind a cascade drop or rely on metadata
        SQLModel.metadata.drop_all(connection)
    # 2. Clear out the connection pool to ensure no stale connections linger
    engine.dispose()


def seed_db() -> None:
    seed_habitats_data(engine)
    seed_municipalities_data(engine)
    seed_carlit_data(engine)
    seed_species_data(engine)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
