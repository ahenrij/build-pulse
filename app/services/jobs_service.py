"""Jobs Service Module."""

from bson import ObjectId
from app.db.session import db
from app.models.job import Job


async def insert(job: Job):
    """Insert a new job into database."""
    result = db.jobs.insert_one(dict(job))
    return db.jobs.find_one({"_id": ObjectId(result.inserted_id)})
