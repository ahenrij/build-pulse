"""Database Session Manager."""

from beanie import init_beanie
import motor
from app.core.config import settings
from app.models.job import Job
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


async def init():
    """Initialize beanie engine."""
    client = motor.motor_asyncio.AsyncIOMotorClient(settings.DATABASE_URL)
    await init_beanie(
        database=client[settings.MONGO_INITDB_DATABASE], document_models=[Job]
    )


# Start the session (PostgreSQL)
engine = create_engine(settings.POSTGRES_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
