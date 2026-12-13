from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import DATABASE as db_info, DATABASE_URL as configured_database_url

DATABASE_URL = configured_database_url or (
    f"postgresql://{db_info['username']}:{db_info['password']}"
    f"@{db_info['host']}:{db_info['port']}/{db_info['database']}"
)

Base = declarative_base()

def get_db_engine():
    return create_engine(DATABASE_URL)

def get_db_session():
    engine = get_db_engine()
    Session = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    return Session()

def create_tables():
    engine = get_db_engine()
    Base.metadata.create_all(bind=engine)
