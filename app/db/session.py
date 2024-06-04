"""Database Session Manager."""

import motor
from app.core.config import settings

client = motor.motor_asyncio.AsyncIOMotorClient(settings.DATABASE_URL)

db = client[settings.MONGO_INITDB_DATABASE]
