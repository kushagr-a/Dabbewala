from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
import os

# load the environment variables from .env file
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")


# create the database engine
engine = create_engine(
    DATABASE_URL, 
    echo=True
)

# function to create the database and tables
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


# function to get a database session
def get_session():
    with Session(engine) as session:
        yield session