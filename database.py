from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Update the connection string with your MySQL credentials
DATABASE_URL = "mysql+pymysql://root:Mysql%40123@localhost:3306/visitor_db"

# Create the engine to talk to the MySQL instance
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# Create a customized Session class for database operations
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class which our database models will inherit from
Base = declarative_base()

# Dependency function to get the DB session for each API request
def get_db():
    db = SessionLocal()
    try:
        yield db  # Provide the session to the route controller
    finally:
        db.close()  # Automatically close the connection when the request finishes