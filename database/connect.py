from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


Databse_url="postgresql://abrs:2005@localhost/db2"

eingin=create_engine(Databse_url)

Seesionlocal=sessionmaker(
    bind=eingin,
    autoflush=False,
    autocommit=False
)


def get_db():
    db=Seesionlocal()
    try:
        yield db
    finally:
        db.close()