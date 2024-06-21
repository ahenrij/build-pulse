"""Copy data from MongoDB to PostgreSQL using information from .env file."""
import pymongo
import json
from tqdm import tqdm
import os
import sqlalchemy as sa
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from models import create_tables, Job

load_dotenv()

# Connexion variables
MONGO_HOST = os.environ.get("MONGO_HOST")
MONGO_PORT = int(os.environ.get("MONGO_PORT", "0"))
MONGO_DB_NAME = os.environ.get("MONGO_INITDB_DATABASE")
MONGO_USER = os.environ.get("MONGO_INITDB_ROOT_USERNAME")
MONGO_PASSWORD = os.environ.get("MONGO_INITDB_ROOT_PASSWORD")

PG_HOST = os.environ.get("POSTGRES_HOST")
PG_PORT = int(os.environ.get("POSTGRES_PORT", "0"))
PG_DB_NAME = os.environ.get("POSTGRES_DATABASE")
PG_USER = os.environ.get("POSTGRES_USER")
PG_PASSWORD = os.environ.get("POSTGRES_PASSWORD")
PG_TABLE_NAME = os.environ.get("POSTGRES_TABLE_NAME")

MONGO_COLLECTION_NAME = "Job"


def get_engine():
    """Get the connection engine to the PostgreSQL database."""
    return sa.create_engine(
        f"postgresql+psycopg2://{os.environ.get('POSTGRES_USER')}:"
        f"{os.environ.get('POSTGRES_PASSWORD')}@{os.environ.get('POSTGRES_HOST')}:"
        f"{os.environ.get('POSTGRES_PORT')}/{os.environ.get('POSTGRES_DATABASE')}"
    )


# Connexion to MongoDB
mongo_client = pymongo.MongoClient(
    f"mongodb://{MONGO_USER}:{MONGO_PASSWORD}@{MONGO_HOST}:{MONGO_PORT}"
)
mongo_db = mongo_client[MONGO_DB_NAME]
mongo_collection = mongo_db[MONGO_COLLECTION_NAME]

## Connexion to PostgreSQL using SQLAlchemy
engine = get_engine()
create_tables(engine)
Session = sessionmaker(bind=engine)
session = Session()


# Data retrieval from MongoDB
mongo_data = mongo_collection.find()

# Data insertion into PostgreSQL
for doc in tqdm(
    mongo_data,
    desc="Inserting documents",
    total=mongo_collection.estimated_document_count(),
):
    data_value = json.dumps(doc, default=str)
    data_value = data_value.replace("NaN", "null")
    job = Job(data=json.loads(data_value))
    session.add(job)

# Commit the changes
session.commit()

# Close the connections
session.close()

print("Data successfully copied !")
