import os

from dotenv import load_dotenv
from sqlmodel import Session, create_engine

load_dotenv(override=True)

engine = create_engine(os.environ.get("DATABASE_URL", "sqlite:///./data/dev.db"))


def get_db_session():
    with Session(engine) as session:
        yield session
